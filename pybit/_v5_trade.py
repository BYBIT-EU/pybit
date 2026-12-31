from ._http_manager import _V5HTTPManager
from .trade import Trade


class TradeHTTP(_V5HTTPManager):
    def amend_order(self, **kwargs):
        """Amend Order.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/order/amend-order
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{Trade.AMEND_ORDER}",
            query=kwargs,
            auth=True,
        )

    def amend_batch_order(self, **kwargs):
        """Batch Amend Order.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/order/batch-amend
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{Trade.BATCH_AMEND_ORDER}",
            query=kwargs,
            auth=True,
        )

    def cancel_batch_order(self, **kwargs):
        """Batch Cancel Order.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/order/batch-cancel
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{Trade.BATCH_CANCEL_ORDER}",
            query=kwargs,
            auth=True,
        )

    def place_batch_order(self, **kwargs):
        """Batch Place Order.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/order/batch-place
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{Trade.BATCH_PLACE_ORDER}",
            query=kwargs,
            auth=True,
        )

    def cancel_all_orders(self, **kwargs):
        """Cancel All Orders.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/order/cancel-all
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{Trade.CANCEL_ALL_ORDERS}",
            query=kwargs,
            auth=True,
        )

    def cancel_order(self, **kwargs):
        """Cancel Order.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/order/cancel-order
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{Trade.CANCEL_ORDER}",
            query=kwargs,
            auth=True,
        )

    def place_order(self, **kwargs):
        """Place Order.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/order/create-order
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{Trade.PLACE_ORDER}",
            query=kwargs,
            auth=True,
        )

    def set_dcp(self, **kwargs):
        """Set Disconnect Cancel All.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/order/dcp
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{Trade.SET_DCP}",
            query=kwargs,
            auth=True,
        )

    def get_open_orders(self, **kwargs):
        """Get Open & Closed Orders.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/order/open-order
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Trade.GET_OPEN_ORDERS}",
            query=kwargs,
            auth=True,
        )

    def get_order_history(self, **kwargs):
        """Get Order History.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/order/order-list
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Trade.GET_ORDER_HISTORY}",
            query=kwargs,
            auth=True,
        )

    def get_borrow_quota(self, **kwargs):
        """Get Borrow Quota (Spot).

        API documentation: https://bybit-eu.github.io/docs-eu/v5/order/spot-borrow-quota
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{Trade.GET_BORROW_QUOTA}",
            query=kwargs,
            auth=True,
        )
