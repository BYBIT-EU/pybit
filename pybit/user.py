from enum import Enum


class User(str, Enum):
    GET_API_KEY_INFORMATION = "/v5/user/query-api"
    CREATE_SUB_API_KEY = "/v5/user/create-sub-api"
    CREATE_SUB_UID = "/v5/user/create-sub-member"
    GET_FRIEND_REFERRALS = "/v5/user/invitation/referrals"
    FREEZE_SUB_UID = "/v5/user/frozen-sub-member"
    GET_ALL_SUB_API_KEYS = "/v5/user/sub-apikeys"
    MODIFY_MASTER_API_KEY = "/v5/user/update-api"
    MODIFY_SUB_API_KEY = "/v5/user/update-sub-api"
    GET_SUB_UID_LIST_UNLIMITED = "/v5/user/submembers"
    DELETE_MASTER_API_KEY = "/v5/user/delete-api"
    DELETE_SUB_API_KEY = "/v5/user/delete-sub-api"
    DELETE_SUB_UID = "/v5/user/del-submember"
    GET_SUB_UID_LIST = "/v5/user/query-sub-members"

    def __str__(self) -> str:
        return self.value
