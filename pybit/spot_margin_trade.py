from enum import Enum


class SpotMarginTrade(str, Enum):
    GET_COIN_STATE = "/v5/spot-margin-trade/coinstate"
    GET_CURRENCY_DATA = "/v5/spot-margin-trade/currency-data"
    HISTORICAL_INTEREST = "/v5/spot-margin-trade/interest-rate-history"
    GET_ISOLATED_COLLATERAL_RATIO = "/v5/spot-margin-trade/isolatedCollateral"
    GET_ISOLATED_POSITION_TIERS = "/v5/spot-margin-trade/isolatedMarginTier"
    GET_MAX_BORROWABLE = "/v5/spot-margin-trade/max-borrowable"
    GET_REPAYMENT_AVAILABLE_AMOUNT = "/v5/spot-margin-trade/repayment-available-amount"
    SET_LEVERAGE = "/v5/spot-margin-trade/set-leverage"
    STATUS_AND_LEVERAGE = "/v5/spot-margin-trade/state"
    TOGGLE_MARGIN_TRADE = "/v5/spot-margin-trade/switch-mode"
    GET_TIERED_COLLATERAL_RATIO = "/v5/spot-margin-trade/collateral"
    VIP_MARGIN_DATA = "/v5/spot-margin-trade/data"

    def __str__(self) -> str:
        return self.value
