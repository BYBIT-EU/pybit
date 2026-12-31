from ._http_manager import _V5HTTPManager
from .strategy import Strategy


class StrategyHTTP(_V5HTTPManager):
    def create_strategy(self, **kwargs):
        """Create Strategy Order.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/strategy/create-strategy
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{Strategy.CREATE_STRATEGY}",
            query=kwargs,
            auth=True,
        )

    def query_strategy_order_list(self, **kwargs):
        """Get Strategy Order List.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/strategy/order-list
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Strategy.QUERY_STRATEGY_ORDER_LIST}",
            query=kwargs,
            auth=True,
        )

    def stop_strategy(self, **kwargs):
        """Stop Strategy.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/strategy/stop-strategy
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{Strategy.STOP_STRATEGY}",
            query=kwargs,
            auth=True,
        )

    def query_strategy_list(self, **kwargs):
        """Get Strategy List.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/strategy/strategy-list
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Strategy.QUERY_STRATEGY_LIST}",
            query=kwargs,
            auth=True,
        )
