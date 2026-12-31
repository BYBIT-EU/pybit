from .exceptions import (
    InvalidChannelTypeError,
    TopicMismatchError,
    UnauthorizedExceptionError,
)
from ._websocket_stream import _V5WebSocketManager
from ._websocket_trading import _V5TradeWebSocketManager
from ._v5_account import AccountHTTP
from ._v5_asset import AssetHTTP
from ._v5_market import MarketHTTP
from ._v5_trade import TradeHTTP
from ._v5_position import PositionHTTP
from ._v5_spot_margin_trade import SpotMarginTradeHTTP
from ._v5_strategy import StrategyHTTP
from ._v5_user import UserHTTP


WSS_NAME = "Unified V5"
PRIVATE_WSS = "wss://{SUBDOMAIN}.{DOMAIN}.{TLD}/v5/private"
PUBLIC_WSS = "wss://{SUBDOMAIN}.{DOMAIN}.{TLD}/v5/public/{CHANNEL_TYPE}"
AVAILABLE_CHANNEL_TYPES = ("spot", "linear", "private")


class HTTP(
    AccountHTTP,
    AssetHTTP,
    MarketHTTP,
    TradeHTTP,
    PositionHTTP,
    SpotMarginTradeHTTP,
    StrategyHTTP,
    UserHTTP,
):
    """Bybit EU V5 REST client."""


class WebSocket(_V5WebSocketManager):
    def _validate_public_topic(self):
        if "/v5/public" not in self.WS_URL:
            raise TopicMismatchError(
                "Requested topic does not match channel_type"
            )

    def _validate_private_topic(self):
        if not self.WS_URL.split("?", 1)[0].endswith("/private"):
            raise TopicMismatchError(
                "Requested topic does not match channel_type"
            )

    def __init__(
        self,
        channel_type: str,
        **kwargs,
    ):
        super().__init__(WSS_NAME, **kwargs)
        if channel_type not in AVAILABLE_CHANNEL_TYPES:
            raise InvalidChannelTypeError(
                f"Channel type is not correct. Available: {AVAILABLE_CHANNEL_TYPES}"
            )

        if channel_type == "private":
            self.WS_URL = PRIVATE_WSS
        else:
            self.WS_URL = PUBLIC_WSS.replace("{CHANNEL_TYPE}", channel_type)
            # Do not pass keys and attempt authentication on a public connection
            self.api_key = None
            self.api_secret = None

        if (
            not self.api_key or not self.api_secret
        ) and channel_type == "private":
            raise UnauthorizedExceptionError(
                "API_KEY or API_SECRET is not set. They both are needed in order to access private topics"
            )

        if channel_type == "private":
            self.WS_URL = self._with_active_time(self.WS_URL)
        elif self.max_active_time is not None:
            raise ValueError("max_active_time is only supported on private or trade connections")
        self._connect(self.WS_URL)

    def position_stream(self, callback):
        """Subscribe to the position stream to see changes to your position data in real-time.

        Push frequency: real-time

        Additional information:
            https://bybit-eu.github.io/docs-eu/v5/websocket/private/position
        """
        self._validate_private_topic()
        topic = "position"
        self.subscribe(topic, callback)

    def order_stream(self, callback):
        """Subscribe to the order stream to see changes to your orders in real-time.

        Push frequency: real-time

        Additional information:
            https://bybit-eu.github.io/docs-eu/v5/websocket/private/order
        """
        self._validate_private_topic()
        topic = "order"
        self.subscribe(topic, callback)

    def execution_stream(self, callback):
        """Subscribe to the execution stream to see your executions in real-time.

        Push frequency: real-time

        Additional information:
            https://bybit-eu.github.io/docs-eu/v5/websocket/private/execution
        """
        self._validate_private_topic()
        topic = "execution"
        self.subscribe(topic, callback)

    def wallet_stream(self, callback):
        """Subscribe to the wallet stream to see changes to your wallet in real-time.

        Push frequency: real-time

        Additional information:
            https://bybit-eu.github.io/docs-eu/v5/websocket/private/wallet
        """
        self._validate_private_topic()
        topic = "wallet"
        self.subscribe(topic, callback)

    def orderbook_stream(self, depth: int, symbol: (str, list), callback):
        """Subscribe to the orderbook stream. Supports different depths.

        Spot and USDC perpetual: depth 1 (10ms) or 50 (20ms).

        Required args:
            symbol (string/list): Symbol name(s)
            depth (int): Orderbook depth

        Additional information:
            https://bybit-eu.github.io/docs-eu/v5/websocket/public/orderbook
        """
        self._validate_public_topic()
        if depth not in (1, 50):
            raise ValueError("Bybit EU orderbook depth must be 1 or 50")
        topic = f"orderbook.{depth}." + "{symbol}"
        self.subscribe(topic, callback, symbol)

    def trade_stream(self, symbol: (str, list), callback):
        """
        Subscribe to the recent trades stream.
        After subscription, you will be pushed trade messages in real-time.

        Push frequency: real-time

        Required args:
            symbol (string/list): Symbol name(s)

         Additional information:
            https://bybit-eu.github.io/docs-eu/v5/websocket/public/trade
        """
        self._validate_public_topic()
        topic = f"publicTrade." + "{symbol}"
        self.subscribe(topic, callback, symbol)

    def ticker_stream(self, symbol: (str, list), callback):
        """Subscribe to the ticker stream.

        Push frequency: 100ms

        Required args:
            symbol (string/list): Symbol name(s)

         Additional information:
            https://bybit-eu.github.io/docs-eu/v5/websocket/public/ticker
        """
        self._validate_public_topic()
        topic = "tickers.{symbol}"
        self.subscribe(topic, callback, symbol)

    def kline_stream(self, interval: int, symbol: (str, list), callback):
        """Subscribe to the klines stream.

        Push frequency: 1-60s

        Required args:
            symbol (string/list): Symbol name(s)
            interval (int): Kline interval

         Additional information:
            https://bybit-eu.github.io/docs-eu/v5/websocket/public/kline
        """
        self._validate_public_topic()
        topic = f"kline.{interval}." + "{symbol}"
        self.subscribe(topic, callback, symbol)


class WebSocketTrading(_V5TradeWebSocketManager):
    def __init__(self, recv_window=0, referral_id="", **kwargs):
        super().__init__(recv_window, referral_id, **kwargs)

    def place_order(self, callback, error_callback=None, **kwargs):
        """Send an order.create request.

        ``callback`` is invoked only for successful responses (retCode == 0).
        If ``error_callback`` is provided, it is invoked for error responses
        (retCode != 0); otherwise error responses are logged and dropped.
        """
        operation = "order.create"
        self._send_order_operation(operation, callback, kwargs, error_callback)

    def amend_order(self, callback, error_callback=None, **kwargs):
        """Send an order.amend request. See :meth:`place_order` for the
        ``callback`` / ``error_callback`` contract."""
        operation = "order.amend"
        self._send_order_operation(operation, callback, kwargs, error_callback)

    def cancel_order(self, callback, error_callback=None, **kwargs):
        """Send an order.cancel request. See :meth:`place_order` for the
        ``callback`` / ``error_callback`` contract."""
        operation = "order.cancel"
        self._send_order_operation(operation, callback, kwargs, error_callback)

    def place_batch_order(self, callback, error_callback=None, **kwargs):
        """Send an order.create-batch request. See :meth:`place_order` for the
        ``callback`` / ``error_callback`` contract."""
        operation = "order.create-batch"
        self._send_order_operation(operation, callback, kwargs, error_callback)

    def amend_batch_order(self, callback, error_callback=None, **kwargs):
        """Send an order.amend-batch request. See :meth:`place_order` for the
        ``callback`` / ``error_callback`` contract."""
        operation = "order.amend-batch"
        self._send_order_operation(operation, callback, kwargs, error_callback)

    def cancel_batch_order(self, callback, error_callback=None, **kwargs):
        """Send an order.cancel-batch request. See :meth:`place_order` for the
        ``callback`` / ``error_callback`` contract."""
        operation = "order.cancel-batch"
        self._send_order_operation(operation, callback, kwargs, error_callback)
