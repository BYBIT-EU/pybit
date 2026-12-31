import hashlib
import hmac
import json
from threading import Event, Thread
from pathlib import Path
import unittest
from unittest.mock import Mock, patch

from requests import Response

from pybit.exceptions import InvalidChannelTypeError, TopicMismatchError, UnauthorizedExceptionError
from pybit.unified_trading import HTTP, WebSocket, WebSocketTrading


class RestTests(unittest.TestCase):
    def test_rest_surface_matches_eu_manifest(self):
        manifest = Path(__file__).with_name("eu_rest_endpoints.tsv")
        session = HTTP()
        self.addCleanup(session.client.close)
        public = {name for name in dir(session) if not name.startswith("_")
                  and callable(getattr(session, name))}
        names = set()
        with patch.object(session, "_submit_request") as send:
            for row in manifest.read_text().splitlines():
                if row.startswith("#"):
                    continue
                name, method, path, auth = row.split("\t")
                names.add(name)
                with self.subTest(name=name):
                    getattr(session, name)(example="value")
                    send.assert_called_with(method=method, path=f"https://api.bybit.eu{path}",
                                            query={"example": "value"}, auth=auth == "1")
        self.assertEqual(public - {"prepare_payload"}, names)
        self.assertEqual(len(names), 116)

    def test_signed_testnet_request(self):
        session = HTTP(testnet=True, api_key="key", api_secret="secret")
        self.addCleanup(session.client.close)
        response = Response()
        response.status_code = 200
        response._content = b'{"retCode":0,"retMsg":"OK","result":{}}'
        with patch.object(session.client, "send", return_value=response) as send:
            session.get_wallet_balance(accountType="UNIFIED", coin="USDC")
            request = send.call_args.args[0]
        query = "accountType=UNIFIED&coin=USDC"
        self.assertEqual(request.url, f"https://api-testnet.bybit.eu/v5/account/wallet-balance?{query}")
        signed = request.headers["X-BAPI-TIMESTAMP"] + "key5000" + query
        expected = hmac.new(b"secret", signed.encode(), hashlib.sha256).hexdigest()
        self.assertEqual(request.headers["X-BAPI-SIGN"], expected)

    def test_spot_margin_signs_without_logging_secrets(self):
        session = HTTP(api_key="secret-api-key", api_secret="secret", log_requests=True)
        self.addCleanup(session.client.close)
        response = Response()
        response.status_code = 200
        response._content = b'{"retCode":0,"retMsg":"OK","result":{}}'
        for method in (session.spot_margin_trade_get_coin_state,
                       session.spot_margin_trade_get_currency_data):
            with patch.object(session.client, "send", return_value=response) as send:
                with self.assertLogs("pybit._http_manager", level="DEBUG") as logs:
                    method(currency="private-parameter")
            headers = send.call_args.args[0].headers
            self.assertEqual(headers["X-BAPI-API-KEY"], "secret-api-key")
            output = "\n".join(logs.output)
            for secret in ("secret-api-key", headers["X-BAPI-SIGN"], "private-parameter"):
                self.assertNotIn(secret, output)

    def test_public_request_does_not_sign(self):
        session = HTTP(api_key="key", api_secret="secret")
        self.addCleanup(session.client.close)
        response = Response()
        response.status_code = 200
        response._content = b'{"retCode":0,"retMsg":"OK","result":{}}'
        with patch.object(session.client, "send", return_value=response) as send:
            session.get_isolated_position_tiers(symbol="BTCEUR")
        request = send.call_args.args[0]
        self.assertEqual(request.url, "https://api.bybit.eu/v5/spot-margin-trade/isolatedMarginTier?symbol=BTCEUR")
        self.assertNotIn("X-BAPI-SIGN", request.headers)


class WebSocketTests(unittest.TestCase):
    @patch("pybit._websocket_stream.websocket.WebSocketApp")
    def test_public_and_private_urls(self, app):
        app.return_value.sock.connected = True
        with patch("pybit._websocket_stream.threading.Thread"), patch("pybit._websocket_stream.threading.Timer"):
            public = WebSocket("linear", testnet=True, api_key="unused")
            private = WebSocket("private", api_key="key", api_secret="secret", max_active_time="1m")
        self.assertEqual(public.endpoint, "wss://stream-testnet.bybit.eu/v5/public/linear")
        self.assertIsNone(public.api_key)
        with self.assertRaises(UnauthorizedExceptionError):
            private.wallet_stream(Mock())
        private._handle_incoming_message({"op": "auth", "success": True})
        for client, name, args, topic in [
            (public, "orderbook_stream", (50, "BTCPERP"), "orderbook.50.BTCPERP"),
            (public, "trade_stream", ("BTCPERP",), "publicTrade.BTCPERP"),
            (public, "ticker_stream", ("BTCPERP",), "tickers.BTCPERP"),
            (public, "kline_stream", (1, "BTCPERP"), "kline.1.BTCPERP"),
            *[(private, f"{name}_stream", (), name)
              for name in ("position", "execution", "order", "wallet")],
        ]:
            with self.subTest(stream=name):
                getattr(client, name)(*args, callback=Mock())
                data = json.loads(client.ws.send.call_args.args[0])
                self.assertEqual(data["op"], "subscribe")
                self.assertEqual(data["args"], [topic])
        private.ws.send.reset_mock()
        private._reset()
        with patch("pybit._websocket_stream.threading.Thread"), patch("pybit._websocket_stream.threading.Timer"):
            private._connect(private.WS_URL)
        self.assertEqual([json.loads(c.args[0])["op"]
                          for c in private.ws.send.call_args_list], ["auth"])
        private._handle_incoming_message({"op": "auth", "success": True})
        private._handle_incoming_message({"op": "auth", "success": True})
        self.assertEqual([json.loads(c.args[0])["op"]
                          for c in private.ws.send.call_args_list],
                         ["auth", "subscribe", "subscribe", "subscribe", "subscribe"])
        self.assertEqual(private.endpoint, "wss://stream.bybit.eu/v5/private?max_active_time=1m")
        with self.assertRaises(TopicMismatchError):
            public.wallet_stream(Mock())
        with self.assertRaises(InvalidChannelTypeError):
            WebSocket("inverse")
        with self.assertRaises(UnauthorizedExceptionError):
            WebSocketTrading()

    @patch("pybit._websocket_stream.websocket.WebSocketApp")
    def test_last_attempt_success_and_immediate_subscription_ack(self, app):
        socket = app.return_value
        socket.sock.connected = False
        with patch("pybit._websocket_stream.threading.Thread") as thread, patch(
            "pybit._websocket_stream.threading.Timer"
        ):
            def connect():
                socket.sock.connected = True
            thread.return_value.start.side_effect = connect
            stream = WebSocket("spot", testnet=True, retries=1)
        callback = Mock()

        def acknowledge(message):
            request = json.loads(message)
            stream._process_subscription_message({"req_id": request["req_id"], "success": True})
            for topic in request["args"]:
                self.assertIs(stream.callback_directory[topic], callback)

        socket.send.side_effect = acknowledge
        stream.trade_stream("BTCUSDC", callback)
        socket.send.side_effect = OSError("send failed")
        with self.assertRaises(OSError):
            stream.trade_stream("ETHUSDC", callback)
        self.assertNotIn("publicTrade.ETHUSDC", stream.callback_directory)
        self.assertEqual(len(stream.subscriptions), 1)

    @patch.object(WebSocket, "_connect")
    def test_duplicate_subscription_is_rejected_while_send_is_pending(self, connect):
        stream = WebSocket("spot")
        stream.ws = Mock()
        stream.ws.sock.connected = True
        sending, release = Event(), Event()
        first, second = Mock(), Mock()

        def send(message):
            sending.set()
            release.wait(2)

        stream.ws.send.side_effect = send
        worker = Thread(target=stream.trade_stream, args=("BTCUSDC", first), daemon=True)
        worker.start()
        try:
            self.assertTrue(sending.wait(1))
            with self.assertRaisesRegex(Exception, "already subscribed"):
                stream.trade_stream("BTCUSDC", second)
        finally:
            release.set()
            worker.join(2)
        self.assertFalse(worker.is_alive())
        stream.ws.send.assert_called_once()
        self.assertIs(stream.callback_directory["publicTrade.BTCUSDC"], first)

    @patch.object(WebSocket, "_connect")
    def test_failed_send_does_not_remove_replacement_subscription(self, connect):
        stream = WebSocket("spot")
        stream.ws = Mock()
        stream.ws.sock.connected = True
        replacement = Mock()

        def send(message):
            request = json.loads(message)
            with patch("pybit._websocket_stream.logger"):
                stream._dispatch(stream.ws, stream._process_subscription_message,
                                 {"req_id": request["req_id"], "success": False})
            stream.ws.send.side_effect = None
            stream.trade_stream("BTCUSDC", replacement)
            raise OSError("original send failed")

        stream.ws.send.side_effect = send
        with self.assertRaisesRegex(OSError, "original send failed"):
            stream.trade_stream("BTCUSDC", Mock())
        self.assertEqual(len(stream.subscriptions), 1)
        self.assertIs(stream.callback_directory["publicTrade.BTCUSDC"], replacement)

    @patch.object(WebSocket, "_connect")
    def test_stream_callback_does_not_block_exit(self, connect):
        stream = WebSocket("spot")
        stream.ws = Mock()
        closed = Event()
        observed = []

        def close():
            stream.exit()
            closed.set()

        def callback(message):
            Thread(target=close, daemon=True).start()
            observed.append(closed.wait(1))

        stream.callback_directory["publicTrade.BTCUSDC"] = callback
        stream._dispatch(stream.ws, stream._on_message, '{"topic":"publicTrade.BTCUSDC"}')
        self.assertEqual(observed, [True])

    def test_auth_rejection_closes_and_preserves_server_reason(self):
        for cls, args, response in [
            (WebSocket, ("private",), {"op": "auth", "success": False, "ret_msg": "key rejected"}),
            (WebSocketTrading, (), {"op": "auth", "retCode": 10004, "retMsg": "key rejected"}),
        ]:
            with self.subTest(client=cls.__name__), patch.object(cls, "_connect"):
                client = cls(*args, api_key="key", api_secret="secret")
                socket = client.ws = Mock()
                client._dispatch(socket, client._on_message, json.dumps(response))
                socket.close.assert_called_once()
                self.assertFalse(client.auth)
                with self.assertRaisesRegex(UnauthorizedExceptionError, "key rejected"):
                    if cls is WebSocket:
                        client.wallet_stream(Mock())
                    else:
                        client.place_order(Mock(), category="spot")

    @patch("pybit._websocket_trading._V5TradeWebSocketManager._connect")
    def test_stale_callbacks_cannot_change_replacement_connection(self, connect):
        trade = WebSocketTrading(api_key="key", api_secret="secret")
        old, current = Mock(), Mock()
        trade.ws = old
        trade._dispatch(old, trade._on_message, '{"op":"auth","retCode":0}')
        error = Mock()
        trade.place_order(Mock(), error, category="spot")
        with patch("pybit._websocket_stream.threading.Thread") as worker:
            trade._dispatch(old, trade._on_close)
            worker.return_value.start.assert_called_once()
            trade._dispatch(old, trade._on_close)
            self.assertEqual(worker.return_value.start.call_count, 1)
        self.assertTrue(error.call_args.args[0]["outcomeUnknown"])

        trade.ws = current
        trade.attempting_connection = False
        trade._dispatch(current, trade._on_message, '{"op":"auth","retCode":0}')
        trade.place_order(Mock(), error, category="spot")
        trade._dispatch(old, trade._on_close)
        trade._dispatch(old, trade._on_error, ConnectionResetError())
        self.assertTrue(trade.auth)
        self.assertEqual(len(trade.callback_directory), 1)
        self.assertEqual(error.call_count, 1)

        with patch("pybit._websocket_stream.threading.Thread") as worker:
            trade.exit()
            trade._dispatch(current, trade._on_error, ConnectionResetError())
            trade._dispatch(current, trade._on_close)
            trade._dispatch(current, trade._on_message, '{"op":"auth","retCode":0}')
            worker.assert_not_called()
        self.assertFalse(trade.auth)
        self.assertEqual(error.call_count, 2)
        current.close.assert_called_once()

    @patch("pybit._websocket_trading._V5TradeWebSocketManager._connect")
    def test_order_entry_operations(self, connect):
        trade = WebSocketTrading(api_key="key", api_secret="secret")
        trade.ws = Mock()
        callback = Mock()
        with self.assertRaises(UnauthorizedExceptionError):
            trade.place_order(callback, category="spot")
        trade.ws.send.assert_not_called()
        trade._handle_incoming_message({"op": "auth", "retCode": 0})
        for method, op in [
            ("place_order", "create"), ("amend_order", "amend"), ("cancel_order", "cancel"),
            ("place_batch_order", "create-batch"), ("amend_batch_order", "amend-batch"),
            ("cancel_batch_order", "cancel-batch"),
        ]:
            with self.subTest(method=method):
                getattr(trade, method)(callback, category="spot")
                payload = json.loads(trade.ws.send.call_args.args[0])
                self.assertEqual(payload["op"], f"order.{op}")
                self.assertEqual(payload["args"], [{"category": "spot"}])
                reply = {"op": payload["op"], "reqId": payload["reqId"], "retCode": 0}
                trade._handle_incoming_message(reply)
                callback.assert_called_with(reply)
