from ._http_manager import _V5HTTPManager
from .market import Market


class MarketHTTP(_V5HTTPManager):
    def get_funding_rate_history(self, **kwargs):
        """Get Funding Rate History.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/market/history-fund-rate
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Market.GET_FUNDING_RATE_HISTORY}",
            query=kwargs,
            auth=False,
        )

    def get_index_price_components(self, **kwargs):
        """Get Index Price Components.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/market/index-components
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Market.GET_INDEX_PRICE_COMPONENTS}",
            query=kwargs,
            auth=False,
        )

    def get_index_price_kline(self, **kwargs):
        """Get Index Price Kline.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/market/index-kline
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Market.GET_INDEX_PRICE_KLINE}",
            query=kwargs,
            auth=False,
        )

    def get_instruments_info(self, **kwargs):
        """Get Instruments Info.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/market/instrument
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Market.GET_INSTRUMENTS_INFO}",
            query=kwargs,
            auth=False,
        )

    def get_kline(self, **kwargs):
        """Get Kline.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/market/kline
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Market.GET_KLINE}",
            query=kwargs,
            auth=False,
        )

    def get_long_short_ratio(self, **kwargs):
        """Get Long Short Ratio.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/market/long-short-ratio
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Market.GET_LONG_SHORT_RATIO}",
            query=kwargs,
            auth=False,
        )

    def get_mark_price_kline(self, **kwargs):
        """Get Mark Price Kline.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/market/mark-kline
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Market.GET_MARK_PRICE_KLINE}",
            query=kwargs,
            auth=False,
        )

    def get_open_interest(self, **kwargs):
        """Get Open Interest.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/market/open-interest
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Market.GET_OPEN_INTEREST}",
            query=kwargs,
            auth=False,
        )

    def get_price_limit(self, **kwargs):
        """Get Order Price Limit.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/market/order-price-limit
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Market.GET_PRICE_LIMIT}",
            query=kwargs,
            auth=False,
        )

    def get_orderbook(self, **kwargs):
        """Get Orderbook.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/market/orderbook
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Market.GET_ORDERBOOK}",
            query=kwargs,
            auth=False,
        )

    def get_premium_index_price_kline(self, **kwargs):
        """Get Premium Index Price Kline.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/market/premium-index-kline
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Market.GET_PREMIUM_INDEX_PRICE_KLINE}",
            query=kwargs,
            auth=False,
        )

    def get_public_trade_history(self, **kwargs):
        """Get Recent Public Trades.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/market/recent-trade
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Market.GET_PUBLIC_TRADING_HISTORY}",
            query=kwargs,
            auth=False,
        )

    def get_risk_limit(self, **kwargs):
        """Get Risk Limit.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/market/risk-limit
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Market.GET_RISK_LIMIT}",
            query=kwargs,
            auth=False,
        )

    def get_tickers(self, **kwargs):
        """Get Tickers.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/market/tickers
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Market.GET_TICKERS}",
            query=kwargs,
            auth=False,
        )

    def get_server_time(self, **kwargs):
        """Get Bybit EU Server Time.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/market/time
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Market.GET_SERVER_TIME}",
            query=kwargs,
            auth=False,
        )
