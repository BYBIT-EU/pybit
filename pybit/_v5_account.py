from ._http_manager import _V5HTTPManager
from .account import Account


class AccountHTTP(_V5HTTPManager):
    def get_account_info(self, **kwargs):
        """Get Account Info.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/account/account-info
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Account.GET_ACCOUNT_INFO}",
            query=kwargs,
            auth=True,
        )

    def get_borrow_history(self, **kwargs):
        """Get Borrow History.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/account/borrow-history
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Account.GET_BORROW_HISTORY}",
            query=kwargs,
            auth=True,
        )

    def get_collateral_info(self, **kwargs):
        """Get Collateral Info.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/account/collateral-info
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Account.GET_COLLATERAL_INFO}",
            query=kwargs,
            auth=True,
        )

    def query_dcp_info(self, **kwargs):
        """Get DCP Info.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/account/dcp-info
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Account.QUERY_DCP_INFO}",
            query=kwargs,
            auth=True,
        )

    def get_fee_rates(self, **kwargs):
        """Get Fee Rate.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/account/fee-rate
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Account.GET_FEE_RATE}",
            query=kwargs,
            auth=True,
        )

    def get_user_setting_config(self, **kwargs):
        """Get Trade Behaviour Config.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/account/get-user-setting-config
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Account.GET_USER_SETTING_CONFIG}",
            query=kwargs,
            auth=True,
        )

    def get_pay_info(self, **kwargs):
        """Get Pay Info.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/account/pay-info
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Account.GET_PAY_INFO}",
            query=kwargs,
            auth=True,
        )

    def repay_liability(self, **kwargs):
        """Repay Liability.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/account/repay-liability
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{Account.REPAY_LIABILITY}",
            query=kwargs,
            auth=True,
        )

    def set_margin_mode(self, **kwargs):
        """Set Margin Mode.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/account/set-margin-mode
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{Account.SET_MARGIN_MODE}",
            query=kwargs,
            auth=True,
        )

    def set_limit_price_action(self, **kwargs):
        """Set Price Limit Behaviour.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/account/set-price-limit
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{Account.SET_LIMIT_PRICE_ACTION}",
            query=kwargs,
            auth=True,
        )

    def get_trade_info_for_analysis(self, **kwargs):
        """Get Trade Info For Analysis.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/account/trade-info-for-analysis
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Account.GET_TRADE_INFO_FOR_ANALYSIS}",
            query=kwargs,
            auth=True,
        )

    def get_transaction_log(self, **kwargs):
        """Get Transaction Log.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/account/transaction-log
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Account.GET_TRANSACTION_LOG}",
            query=kwargs,
            auth=True,
        )

    def get_transferable_amount(self, **kwargs):
        """Get Transferable Amount (Unified).

        API documentation: https://bybit-eu.github.io/docs-eu/v5/account/unified-trans-amnt
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Account.GET_TRANSFERABLE_AMOUNT}",
            query=kwargs,
            auth=True,
        )

    def get_wallet_balance(self, **kwargs):
        """Get Wallet Balance.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/account/wallet-balance
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Account.GET_WALLET_BALANCE}",
            query=kwargs,
            auth=True,
        )
