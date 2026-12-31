import websocket
import threading
import time
import json
from urllib.parse import urlencode
from ._http_manager import generate_signature
import logging
import copy
from uuid import uuid4
from . import _helpers
from .exceptions import UnauthorizedExceptionError


logger = logging.getLogger(__name__)


SUBDOMAIN_TESTNET = "stream-testnet"
SUBDOMAIN_MAINNET = "stream"
DOMAIN_MAIN = "bybit"
TLD_MAIN = "eu"
SOCKET_WAIT_INTERVAL = 0.01


class _WebSocketManager:
    def __init__(
        self,
        _callback_function,
        ws_name,
        testnet=False,
        tld="",
        domain="",
        rsa_authentication=False,
        api_key=None,
        api_secret=None,
        ping_interval=20,
        ping_timeout=10,
        retries=10,
        restart_on_error=True,
        trace_logging=False,
        private_auth_expire=1,
        max_active_time=None,
        subscription_timeout=10,
    ):
        self.testnet = testnet
        self.domain = domain
        self.tld = tld
        self.rsa_authentication = rsa_authentication
        if not 0 < subscription_timeout < float("inf"):
            raise ValueError("subscription_timeout must be positive and finite")
        self.subscription_timeout = subscription_timeout
        self.max_active_time = max_active_time
        # Set API keys.
        self.api_key = api_key
        self.api_secret = api_secret

        self.callback = _callback_function
        self._custom_callback = False
        self.ws_name = ws_name
        if api_key:
            self.ws_name += " (Auth)"
        
        # Delta time for private auth expiration in seconds
        self.private_auth_expire = private_auth_expire

        # Setup the callback directory following the format:
        #   {
        #       "topic_name": function
        #   }
        self.callback_directory = {}

        # Record the subscriptions made so that we can resubscribe if the WSS
        # connection is broken.
        self.subscriptions = []

        # Set ping settings.
        self.ping_interval = ping_interval
        self.ping_timeout = ping_timeout
        self.custom_ping_message = json.dumps({"op": "ping"})
        self.custom_ping_timer = None
        self.retries = retries

        # Other optional data handling settings.
        self.handle_error = restart_on_error

        # Enable websocket-client's trace logging for extra debug information
        # on the websocket connection, including the raw sent & recv messages
        websocket.enableTrace(trace_logging)

        # Set initial state, initialize dictionary and connect.
        self._lifecycle_lock = threading.RLock()
        self._callback_context = threading.local()
        self._shutdown = False
        self._reset()
        self.attempting_connection = False

    def _on_open(self):
        """
        Log WS open.
        """
        logger.debug(f"WebSocket {self.ws_name} opened.")

    def _on_message(self, message):
        """
        Parse incoming messages.
        """
        message = json.loads(message)
        if self._is_custom_pong(message):
            return
        else:
            if self._custom_callback:
                self._notify(self.callback, message)
            else:
                self.callback(message)

    def is_connected(self):
        try:
            if self.ws.sock.connected:
                return True
            else:
                return False
        except AttributeError:
            return False

    def _with_active_time(self, url):
        if self.max_active_time is None:
            return url
        return f"{url}?{urlencode({'max_active_time': self.max_active_time})}"

    def _run_after_unlock(self, operation):
        # Nested operations share the outer queue so callbacks never run
        # while the outer operation still owns the lifecycle lock.
        if hasattr(self._callback_context, "queue"):
            return operation()
        queue = self._callback_context.queue = []
        try:
            with self._lifecycle_lock:
                return operation()
        finally:
            del self._callback_context.queue
            for callback, args in queue:
                callback(*args)

    def _notify(self, callback, *args):
        queue = getattr(self._callback_context, "queue", None)
        if queue is None:
            callback(*args)
        else:
            queue.append((callback, args))

    def _dispatch(self, socket, handler, *args):
        def handle_current():
            if not self._shutdown and socket is self.ws:
                handler(*args)

        self._run_after_unlock(handle_current)

    def _connect(self, url):
        with self._lifecycle_lock:
            if self._shutdown:
                return
            self.attempting_connection = True
        try:
            subdomain = SUBDOMAIN_TESTNET if self.testnet else SUBDOMAIN_MAINNET
            self.endpoint = url.format(
                SUBDOMAIN=subdomain, DOMAIN=self.domain or DOMAIN_MAIN,
                TLD=self.tld or TLD_MAIN,
            )
            attempts = 0
            while self.retries == 0 or attempts < self.retries:
                with self._lifecycle_lock:
                    if self._shutdown:
                        return
                    socket = websocket.WebSocketApp(
                        url=self.endpoint,
                        on_message=lambda ws, msg: self._dispatch(ws, self._on_message, msg),
                        on_close=lambda ws, *args: self._dispatch(ws, self._on_close),
                        on_open=lambda ws: self._dispatch(ws, self._on_open),
                        on_error=lambda ws, err: self._dispatch(ws, self._on_error, err),
                        on_pong=lambda ws, msg: self._dispatch(ws, self._on_pong),
                    )
                    self.ws = socket
                    thread = threading.Thread(
                        target=socket.run_forever,
                        kwargs=dict(ping_interval=self.ping_interval, ping_timeout=self.ping_timeout),
                        daemon=True,
                    )
                    self.wst = thread
                    thread.start()
                attempts += 1
                while thread.is_alive() and not self.is_connected() and not self._shutdown:
                    time.sleep(SOCKET_WAIT_INTERVAL)
                with self._lifecycle_lock:
                    if self._shutdown:
                        return
                    if socket is self.ws and self.is_connected():
                        if self.api_key and self.api_secret:
                            self._auth()
                        else:
                            self._resubscribe_to_topics()
                        self._send_initial_ping()
                        self.attempting_connection = False
                        return
            raise websocket.WebSocketTimeoutException(
                f"WebSocket {self.ws_name} ({self.endpoint}) exhausted its connection attempts"
            )
        finally:
            with self._lifecycle_lock:
                self.attempting_connection = False

    def _resubscribe_to_topics(self):
        messages = self.subscriptions.values() if self.subscriptions else ()
        for message in tuple(messages):
            self.ws.send(message)

    def _require_auth(self):
        if self.auth_error is not None:
            raise UnauthorizedExceptionError(self.auth_error)
        if not self.auth:
            raise UnauthorizedExceptionError("WebSocket authentication is not complete")

    def _reject_auth(self, message):
        self.auth = False
        code = message.get("retCode", message.get("ret_code"))
        reason = message.get("retMsg") or message.get("ret_msg") or "Server rejected credentials"
        self.auth_error = f"WebSocket authentication rejected: {reason}"
        if code is not None:
            self.auth_error += f" (code {code})"
        self.exit()

    def _auth(self):
        """
        Prepares authentication signature per Bybit API specifications.
        """

        expires = _helpers.generate_timestamp() + (self.private_auth_expire * 1000)

        param_str = f"GET/realtime{expires}"

        signature = generate_signature(
            self.rsa_authentication, self.api_secret, param_str
        )

        # Authenticate with API.
        self.ws.send(
            json.dumps(
                {"op": "auth", "args": [self.api_key, expires, signature]}
            )
        )

    def _on_error(self, error):
        logger.warning("WebSocket %s error: %s", self.ws_name, type(error).__name__)

    def _on_close(self):
        self._stop_custom_ping_timer()
        self._connection_lost()
        if self._shutdown or self.attempting_connection or not self.handle_error:
            return
        self.attempting_connection = True
        self._reset()
        threading.Thread(target=self._reconnect, daemon=True).start()

    def _reconnect(self):
        with self._lifecycle_lock:
            if self._shutdown:
                self.attempting_connection = False
                return
        try:
            self._connect(self.endpoint)
        except (OSError, websocket.WebSocketException):
            logger.warning("WebSocket %s could not reconnect", self.ws_name, exc_info=True)

    def _connection_lost(self):
        self.auth = False

    def _on_pong(self):
        """
        Sends a custom ping upon the receipt of the pong frame.

        The websocket library will automatically send ping frames. However, to
        ensure the connection to Bybit stays open, we need to send a custom
        ping message separately from this. When we receive the response to the
        ping frame, this method is called, and we will send the custom ping as
        a normal OPCODE_TEXT message and not an OPCODE_PING.
        """
        self._send_custom_ping()

    def _send_custom_ping(self):
        if self.exited or not self.is_connected():
            return

        try:
            self.ws.send(self.custom_ping_message)
        except websocket.WebSocketConnectionClosedException:
            logger.debug(
                f"WebSocket {self.ws_name} closed before custom ping could be sent."
            )

    def _send_initial_ping(self):
        """https://github.com/bybit-exchange/pybit/issues/164"""
        self._stop_custom_ping_timer()
        self.custom_ping_timer = threading.Timer(
            self.ping_interval, self._dispatch, args=(self.ws, self._send_custom_ping)
        )
        self.custom_ping_timer.daemon = True
        self.custom_ping_timer.start()

    def _stop_custom_ping_timer(self):
        if self.custom_ping_timer is not None:
            self.custom_ping_timer.cancel()
            self.custom_ping_timer = None

    @staticmethod
    def _is_custom_pong(message):
        """
        Referring to OPCODE_TEXT pongs from Bybit, not OPCODE_PONG.
        """
        if message.get("ret_msg") == "pong" or message.get("op") == "pong":
            return True

    def _reset(self):
        """
        Set state booleans and initialize dictionary.
        """
        self._stop_custom_ping_timer()
        self.exited = False
        self.auth = False
        self.auth_error = None
        self.data = {}

    def exit(self):
        """Permanently close this client and suppress automatic reconnects."""
        def mark_closed():
            if self._shutdown:
                return
            self._shutdown = True
            self.exited = True
            self._connection_lost()
            self._stop_custom_ping_timer()
            socket = getattr(self, "ws", None)
            if socket is not None:
                self._notify(socket.close)

        self._run_after_unlock(mark_closed)


class _V5WebSocketManager(_WebSocketManager):
    def __init__(self, ws_name, **kwargs):
        # Pending requests belong to the current connection.
        self.pending_unsubscriptions = {}
        callback_function = (
            kwargs.pop("callback_function")
            if kwargs.get("callback_function")
            else self._handle_incoming_message
        )
        super().__init__(callback_function, ws_name, **kwargs)
        self._custom_callback = callback_function != self._handle_incoming_message

        self.subscriptions = {}

        self.standard_private_topics = ["position", "execution", "order", "wallet"]

    def _reset(self):
        super()._reset()
        self.pending_unsubscriptions.clear()

    def subscribe(
            self,
            topic: str,
            callback,
            symbol: (str, list) = False
    ):

        def prepare_subscription_args(list_of_symbols):
            """
            Prepares the topic for subscription by formatting it with the
            desired symbols.
            """

            if topic in self.standard_private_topics:
                # private topics do not support filters
                return [topic]

            topics = []
            for single_symbol in list_of_symbols:
                topics.append(topic.format(symbol=single_symbol))
            return topics

        if type(symbol) == str:
            symbol = [symbol]

        if self.api_key and self.api_secret:
            self._require_auth()

        subscription_args = prepare_subscription_args(symbol)

        req_id = str(uuid4())

        subscription_message = json.dumps(
            {"op": "subscribe", "req_id": req_id, "args": subscription_args}
        )
        deadline = time.monotonic() + self.subscription_timeout
        while True:
            with self._lifecycle_lock:
                connected = self.is_connected()
                if self.exited or (not connected and not self.attempting_connection):
                    raise websocket.WebSocketConnectionClosedException("WebSocket is closed")
                if connected:
                    if self.api_key and self.api_secret:
                        self._require_auth()
                    self._check_callback_directory(subscription_args)
                    socket = self.ws
                    self.subscriptions[req_id] = subscription_message
                    for topic in subscription_args:
                        self._set_callback(topic, callback)
                    break
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise websocket.WebSocketTimeoutException("Timed out waiting to subscribe")
            time.sleep(min(0.1, remaining))
        try:
            socket.send(subscription_message)
        except Exception:
            with self._lifecycle_lock:
                # An acknowledgement may already have removed this request,
                # allowing another caller to reserve the same topic.
                registered = self.subscriptions.pop(req_id, None)
                if registered is not None:
                    for topic in json.loads(registered)["args"]:
                        self.callback_directory.pop(topic, None)
            raise

    def unsubscribe(self, topic: str):

        """
        Unsubscribe from a given topic.

        This method searches the active subscriptions for the specified topic,
        constructs an unsubscribe message, and sends it through the WebSocket
        connection.
        """

        if topic in self.pending_unsubscriptions.values():
            return

        if topic in self.get_subscription_topics():
            # Only the given topic is sent, because a subscription can hold
            # several. The new `req_id` lets `_process_unsubscription_message`
            # tell which topic the server's response refers to.
            req_id = str(uuid4())
            self.pending_unsubscriptions[req_id] = topic
            unsub_message = {
                "op": "unsubscribe", "req_id": req_id, "args": [topic]
            }

            try:
                self.ws.send(json.dumps(unsub_message))
            except Exception:
                self.pending_unsubscriptions.pop(req_id, None)
                raise
            logger.debug("Unsubscribe request sent for topic: %s", topic)
        else:
            logger.error("Couldn't find active subscription for topic: %s", topic)

    def get_subscription_topics(self):
        """
        Retrieve all subscribed topics.

        Returns:
            list[str]: A list of topic strings that the client is currently subscribed to.
        """
        topics = []
        subscription_values = list(self.subscriptions.values())

        for subscription in subscription_values:
            data = json.loads(subscription)

            for topic in data["args"]:
                topics.append(topic)

        return topics

    def _initialise_local_data(self, topic):
        # Create self.data
        try:
            self.data[topic]
        except KeyError:
            self.data[topic] = []

    def _process_delta_orderbook(self, message, topic):
        self._initialise_local_data(topic)

        # Record the initial snapshot.
        if "snapshot" in message["type"]:
            self.data[topic] = message["data"]
            return

        # Make updates according to delta response.
        book_sides = {"b": message["data"]["b"], "a": message["data"]["a"]}
        self.data[topic]["u"]=message["data"]["u"]
        self.data[topic]["seq"]=message["data"]["seq"]

        for side, entries in book_sides.items():
            for entry in entries:
                # Delete.
                if float(entry[1]) == 0:
                    index = _helpers.find_index(
                        self.data[topic][side], entry, 0
                    )
                    self.data[topic][side].pop(index)
                    continue

                # Insert.
                price_level_exists = entry[0] in [
                    level[0] for level in self.data[topic][side]
                ]
                if not price_level_exists:
                    self.data[topic][side].append(entry)
                    continue

                # Update.
                qty_changed = entry[1] != next(
                    level[1]
                    for level in self.data[topic][side]
                    if level[0] == entry[0]
                )
                if price_level_exists and qty_changed:
                    index = _helpers.find_index(
                        self.data[topic][side], entry, 0
                    )
                    self.data[topic][side][index] = entry
                    continue

    def _process_delta_ticker(self, message, topic):
        self._initialise_local_data(topic)

        # Record the initial snapshot.
        if "snapshot" in message["type"]:
            self.data[topic] = message["data"]

        # Make updates according to delta response.
        elif "delta" in message["type"]:
            for key, value in message["data"].items():
                self.data[topic][key] = value

    def _process_auth_message(self, message):
        # If we get successful futures auth, notify user
        if message.get("success") is True:
            logger.debug(f"Authorization for {self.ws_name} successful.")
            if not self.auth:
                self._resubscribe_to_topics()
                self.auth = True
        # If we get unsuccessful auth, notify user.
        elif message.get("success") is False or message.get("type") == "error":
            self._reject_auth(message)

    def _process_subscription_message(self, message):
        req_id = message.get("req_id")
        request = self.subscriptions.get(req_id) if req_id else None
        if request is None:
            if message.get("success") is False:
                logger.warning("Subscription failed without a matching request ID: %s",
                               message.get("ret_msg"))
            return
        topics = json.loads(request)["args"]

        if message.get("success") is True:
            logger.debug("Subscription to %s successful.", topics)
        elif message.get("success") is False:
            logger.error("Couldn't subscribe: %s", message.get("ret_msg"))
            self.subscriptions.pop(req_id, None)
            for topic in topics:
                self.callback_directory.pop(topic, None)

    def _process_unsubscription_message(self,message):
        if message.get("req_id"):
            topic = self.pending_unsubscriptions.pop(message["req_id"], None)
            if message.get("success") is True and topic is not None:
                self._remove_subscription_topic(topic) # Remove from active subscriptions
                self.callback_directory.pop(topic, None) # Remove topic from callbacks
                logger.debug(f"Unsubscription from {topic} successful.")
            else:
                logger.error("Unsubscription for request_id '%s' failed. Message: %s", message["req_id"], message)

    def _remove_subscription_topic(self, topic):
        for req_id, subscription in list(self.subscriptions.items()):
            message = json.loads(subscription)
            if topic not in message["args"]:
                continue
            message["args"] = [arg for arg in message["args"] if arg != topic]
            if message["args"]:
                self.subscriptions[req_id] = json.dumps(message)
            else:
                self.subscriptions.pop(req_id)

    def _process_normal_message(self, message):
        topic = message["topic"]
        if "orderbook" in topic:
            self._process_delta_orderbook(message, topic)
            callback_data = copy.deepcopy(message)
            callback_data["type"] = "snapshot"
            callback_data["data"] = self.data[topic]
        elif "tickers" in topic:
            self._process_delta_ticker(message, topic)
            callback_data = copy.deepcopy(message)
            callback_data["type"] = "snapshot"
            callback_data["data"] = self.data[topic]
        else:
            callback_data = message
        callback_function = self._get_callback(topic)
        self._notify(callback_function, callback_data)

    def _handle_incoming_message(self, message):
        def is_auth_message():
            if (
                message.get("op") == "auth"
                or message.get("type") == "AUTH_RESP"
            ):
                return True
            else:
                return False

        def is_subscription_message():
            if (
                message.get("op") == "subscribe"
                or message.get("type") == "COMMAND_RESP"
            ):
                return True
            else:
                return False
        def is_unsubscription_message():
            if message.get("op") == "unsubscribe":
                return True
            else:
                return False

        if is_auth_message():
            self._process_auth_message(message)
        elif is_subscription_message():
            self._process_subscription_message(message)
        elif is_unsubscription_message():
            self._process_unsubscription_message(message)
        else:
            self._process_normal_message(message)

    def _check_callback_directory(self, topics):
        for topic in topics:
            if topic in self.callback_directory:
                raise Exception(
                    f"You have already subscribed to this topic: " f"{topic}"
                )

    def _set_callback(self, topic, callback_function):
        self.callback_directory[topic] = callback_function

    def _get_callback(self, topic):
        return self.callback_directory[topic]

    def _pop_callback(self, topic):
        self.callback_directory.pop(topic)
