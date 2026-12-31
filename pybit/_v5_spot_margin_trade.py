from ._http_manager import _V5HTTPManager
from .spot_margin_trade import SpotMarginTrade


class SpotMarginTradeHTTP(_V5HTTPManager):
    def spot_margin_trade_get_coin_state(self, **kwargs):
        """Get Coin State.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/spot-margin-uta/coinstate
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{SpotMarginTrade.GET_COIN_STATE}",
            query=kwargs,
            auth=True,
        )

    def spot_margin_trade_get_currency_data(self, **kwargs):
        """Get Currency Data.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/spot-margin-uta/currency-data
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{SpotMarginTrade.GET_CURRENCY_DATA}",
            query=kwargs,
            auth=True,
        )

    def spot_margin_trade_get_historical_interest_rate(self, **kwargs):
        """Get Historical Interest Rate.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/spot-margin-uta/historical-interest
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{SpotMarginTrade.HISTORICAL_INTEREST}",
            query=kwargs,
            auth=True,
        )

    def get_isolated_collateral_ratio(self, **kwargs):
        """Get Isolated Collateral Ratio.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/spot-margin-uta/isolated-collateral-ratio
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{SpotMarginTrade.GET_ISOLATED_COLLATERAL_RATIO}",
            query=kwargs,
            auth=False,
        )

    def get_isolated_position_tiers(self, **kwargs):
        """Get Isolated Position Tiers.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/spot-margin-uta/isolated-position-tiers
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{SpotMarginTrade.GET_ISOLATED_POSITION_TIERS}",
            query=kwargs,
            auth=False,
        )

    def spot_margin_trade_get_max_borrowable(self, **kwargs):
        """Get Max Borrowable Amount.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/spot-margin-uta/max-borrowable
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{SpotMarginTrade.GET_MAX_BORROWABLE}",
            query=kwargs,
            auth=True,
        )

    def spot_margin_trade_get_repayment_available_amount(self, **kwargs):
        """Get Available Amount to Repay.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/spot-margin-uta/repayment-available-amount
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{SpotMarginTrade.GET_REPAYMENT_AVAILABLE_AMOUNT}",
            query=kwargs,
            auth=True,
        )

    def spot_margin_trade_set_leverage(self, **kwargs):
        """Set Leverage.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/spot-margin-uta/set-leverage
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{SpotMarginTrade.SET_LEVERAGE}",
            query=kwargs,
            auth=True,
        )

    def spot_margin_trade_get_status_and_leverage(self, **kwargs):
        """Get Status And Leverage.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/spot-margin-uta/status
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{SpotMarginTrade.STATUS_AND_LEVERAGE}",
            query=kwargs,
            auth=True,
        )

    def spot_margin_trade_toggle_margin_trade(self, **kwargs):
        """Toggle Margin Trade.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/spot-margin-uta/switch-mode
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{SpotMarginTrade.TOGGLE_MARGIN_TRADE}",
            query=kwargs,
            auth=True,
        )

    def get_tiered_collateral_ratio(self, **kwargs):
        """Get Tiered Collateral Ratio.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/spot-margin-uta/tier-collateral-ratio
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{SpotMarginTrade.GET_TIERED_COLLATERAL_RATIO}",
            query=kwargs,
            auth=False,
        )

    def spot_margin_trade_get_vip_margin_data(self, **kwargs):
        """Get VIP Margin Data.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/spot-margin-uta/vip-margin
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{SpotMarginTrade.VIP_MARGIN_DATA}",
            query=kwargs,
            auth=False,
        )
