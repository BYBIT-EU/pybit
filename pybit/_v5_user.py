from ._http_manager import _V5HTTPManager
from .user import User


class UserHTTP(_V5HTTPManager):
    def get_api_key_information(self, **kwargs):
        """Get API Key Information.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/user/apikey-info
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{User.GET_API_KEY_INFORMATION}",
            query=kwargs,
            auth=True,
        )

    def create_sub_api_key(self, **kwargs):
        """Create Sub UID API Key.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/user/create-subuid-apikey
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{User.CREATE_SUB_API_KEY}",
            query=kwargs,
            auth=True,
        )

    def create_sub_uid(self, **kwargs):
        """Create Sub UID.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/user/create-subuid
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{User.CREATE_SUB_UID}",
            query=kwargs,
            auth=True,
        )

    def get_friend_referrals(self, **kwargs):
        """Get Friend Referrals.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/user/friend-referral
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{User.GET_FRIEND_REFERRALS}",
            query=kwargs,
            auth=True,
        )

    def freeze_sub_uid(self, **kwargs):
        """Freeze Sub UID.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/user/froze-subuid
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{User.FREEZE_SUB_UID}",
            query=kwargs,
            auth=True,
        )

    def get_all_sub_api_keys(self, **kwargs):
        """Get Sub Account All API Keys.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/user/list-sub-apikeys
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{User.GET_ALL_SUB_API_KEYS}",
            query=kwargs,
            auth=True,
        )

    def modify_master_api_key(self, **kwargs):
        """Modify Master API Key.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/user/modify-master-apikey
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{User.MODIFY_MASTER_API_KEY}",
            query=kwargs,
            auth=True,
        )

    def modify_sub_api_key(self, **kwargs):
        """Modify Sub API Key.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/user/modify-sub-apikey
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{User.MODIFY_SUB_API_KEY}",
            query=kwargs,
            auth=True,
        )

    def get_sub_uid_list_unlimited(self, **kwargs):
        """Get Sub UID List (Unlimited).

        API documentation: https://bybit-eu.github.io/docs-eu/v5/user/page-subuid
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{User.GET_SUB_UID_LIST_UNLIMITED}",
            query=kwargs,
            auth=True,
        )

    def delete_master_api_key(self, **kwargs):
        """Delete Master API Key.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/user/rm-master-apikey
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{User.DELETE_MASTER_API_KEY}",
            query=kwargs,
            auth=True,
        )

    def delete_sub_api_key(self, **kwargs):
        """Delete Sub API Key.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/user/rm-sub-apikey
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{User.DELETE_SUB_API_KEY}",
            query=kwargs,
            auth=True,
        )

    def delete_sub_uid(self, **kwargs):
        """Delete Sub UID.

        API documentation: https://bybit-eu.github.io/docs-eu/v5/user/rm-subuid
        """
        return self._submit_request(
            method="POST",
            path=f"{self.endpoint}{User.DELETE_SUB_UID}",
            query=kwargs,
            auth=True,
        )

    def get_sub_uid_list(self, **kwargs):
        """Get Sub UID List (Limited).

        API documentation: https://bybit-eu.github.io/docs-eu/v5/user/subuid-list
        """
        return self._submit_request(
            method="GET",
            path=f"{self.endpoint}{User.GET_SUB_UID_LIST}",
            query=kwargs,
            auth=True,
        )
