from enum import Enum


class Account(str, Enum):
    GET_ACCOUNT_INFO = "/v5/account/info"
    GET_BORROW_HISTORY = "/v5/account/borrow-history"
    GET_COLLATERAL_INFO = "/v5/account/collateral-info"
    QUERY_DCP_INFO = "/v5/account/query-dcp-info"
    GET_FEE_RATE = "/v5/account/fee-rate"
    GET_USER_SETTING_CONFIG = "/v5/account/user-setting-config"
    GET_PAY_INFO = "/v5/account/pay-info"
    REPAY_LIABILITY = "/v5/account/quick-repayment"
    SET_MARGIN_MODE = "/v5/account/set-margin-mode"
    SET_LIMIT_PRICE_ACTION = "/v5/account/set-limit-px-action"
    GET_TRADE_INFO_FOR_ANALYSIS = "/v5/account/trade-info-for-analysis"
    GET_TRANSACTION_LOG = "/v5/account/transaction-log"
    GET_TRANSFERABLE_AMOUNT = "/v5/account/withdrawal"
    GET_WALLET_BALANCE = "/v5/account/wallet-balance"

    def __str__(self) -> str:
        return self.value
