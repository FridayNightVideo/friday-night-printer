from typing import Any
from devfu.flask.auth import DevFUAuth

class FridayNightsPrintServiceAuth(DevFUAuth):
    def can_list(self, asset: str, user: dict) -> bool:
        return True

    def can_access(self, asset: str, value: Any, user: dict) -> bool:
        return True

    def can_create(self, asset: str, data: dict, user: dict) -> bool:
        return True

    def can_modify(self, asset: str, value: Any, user: dict) -> bool:
        return True

    def can_delete(self, asset: str, value: Any, user: dict) -> bool:
        return True

    def is_global_admin(self, user: dict) -> bool:
        return False

    def can_perform_action(self, asset: str, action: str, method: str, args: dict, user: dict) -> bool:
        return True