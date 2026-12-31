from ._http_manager import _V5HTTPManager
from .position import Position


class PositionHTTP(_V5HTTPManager):
    def get_executions(self, **kwargs):
        """Get Trade History.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/order/execution
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Position.GET_EXECUTIONS}",
            query=kwargs,
            auth=True,
        )

    def set_auto_add_margin(self, **kwargs):
        """Set Auto Add Margin.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/position/auto-add-margin
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{Position.SET_AUTO_ADD_MARGIN}",
            query=kwargs,
            auth=True,
        )

    def get_closed_pnl(self, **kwargs):
        """Get Closed PnL.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/position/close-pnl
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Position.GET_CLOSED_PNL}",
            query=kwargs,
            auth=True,
        )

    def set_leverage(self, **kwargs):
        """Set Leverage.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/position/leverage
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{Position.SET_LEVERAGE}",
            query=kwargs,
            auth=True,
        )

    def add_or_reduce_margin(self, **kwargs):
        """Add Or Reduce Margin.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/position/manual-add-margin
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{Position.ADD_MARGIN}",
            query=kwargs,
            auth=True,
        )

    def switch_position_mode(self, **kwargs):
        """Switch Position Mode.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/position/position-mode
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{Position.SWITCH_POSITION_MODE}",
            query=kwargs,
            auth=True,
        )

    def get_positions(self, **kwargs):
        """Get Position Info.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/position/position
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Position.GET_POSITIONS}",
            query=kwargs,
            auth=True,
        )

    def set_trading_stop(self, **kwargs):
        """Set Trading Stop.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/position/trading-stop
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{Position.SET_TRADING_STOP}",
            query=kwargs,
            auth=True,
        )
