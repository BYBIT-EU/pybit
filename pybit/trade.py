from enum import Enum


class Trade(str, Enum):
    AMEND_ORDER = "/v5/order/amend"
    BATCH_AMEND_ORDER = "/v5/order/amend-batch"
    BATCH_CANCEL_ORDER = "/v5/order/cancel-batch"
    BATCH_PLACE_ORDER = "/v5/order/create-batch"
    CANCEL_ALL_ORDERS = "/v5/order/cancel-all"
    CANCEL_ORDER = "/v5/order/cancel"
    PLACE_ORDER = "/v5/order/create"
    SET_DCP = "/v5/order/disconnected-cancel-all"
    GET_OPEN_ORDERS = "/v5/order/realtime"
    GET_ORDER_HISTORY = "/v5/order/history"
    GET_BORROW_QUOTA = "/v5/order/spot-borrow-check"

    def __str__(self) -> str:
        return self.value
