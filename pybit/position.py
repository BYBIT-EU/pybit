from enum import Enum


class Position(str, Enum):
    GET_EXECUTIONS = "/v5/execution/list"
    SET_AUTO_ADD_MARGIN = "/v5/position/set-auto-add-margin"
    GET_CLOSED_PNL = "/v5/position/closed-pnl"
    SET_LEVERAGE = "/v5/position/set-leverage"
    ADD_MARGIN = "/v5/position/add-margin"
    SWITCH_POSITION_MODE = "/v5/position/switch-mode"
    GET_POSITIONS = "/v5/position/list"
    SET_TRADING_STOP = "/v5/position/trading-stop"

    def __str__(self) -> str:
        return self.value
