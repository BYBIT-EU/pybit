from enum import Enum


class Strategy(str, Enum):
    CREATE_STRATEGY = "/v5/strategy/create"
    QUERY_STRATEGY_ORDER_LIST = "/v5/strategy/order-list"
    STOP_STRATEGY = "/v5/strategy/stop"
    QUERY_STRATEGY_LIST = "/v5/strategy/list"

    def __str__(self) -> str:
        return self.value
