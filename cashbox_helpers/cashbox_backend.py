import json
from typing import List

import requests

from cashbox_helpers.cashbox_info import OrgInfo


def flip_settings(settings: dict, settings_name: str, settings_type: str = "backendSettings") -> dict:
    settings["settings"][settings_type][settings_name] = not settings["settings"][settings_type][settings_name]
    return {
        "settings": settings["settings"][settings_type],
        "previousVersion": settings["versions"]["backendVersion"],
    }


def get_org_infos(backend_url: str, cashbox_id: str) -> List[OrgInfo]:
    with CashboxBackend(backend_url, cashbox_id) as cs:
        settings = cs.get_cashbox_settings_json()
    legal_entities = settings["settings"]["backendSettings"]["legalEntities"]
    return [OrgInfo(inn=i["inn"], legalEntityId=i["legalEntityId"], kpp=i["kpp"], name=i["name"]) for i in
            legal_entities]


class CashboxBackend:
    """backend_url - адрес из конфига Кассы"""

    def __init__(self, backend_url: str, cashbox_id: str):
        self.cashbox_id = cashbox_id
        self.backend_url = backend_url
        self.base_url = self.backend_url + ":443/cashboxApi/backend/v2/cashbox/"
        self.settings_url = f"{self.base_url}{cashbox_id}/settings"
        self.backend_settings_url = f"{self.base_url}{cashbox_id}/settings/backend"
        self.app_settings_url = f"{self.base_url}{cashbox_id}/settings/app"
        self.shift_url = f"{self.base_url}{cashbox_id}/shift"
        self.service_info_url = f"{self.base_url}{cashbox_id}/serviceInfo"
        self.reset_token_url = f"{self.base_url}{cashbox_id}/resetPassword"

    def __enter__(self):
        session = requests.session()
        session.auth = ("admin", "psw")
        session.headers["Accept"] = "application/json"
        self.session = session
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.session.close()

    def get_as_json(self, url: str):
        result = self.session.get(url)
        result.raise_for_status()
        return json.loads(result.content)

    def post(self, url: str, body: str):
        self.session.headers["Content-Type"] = "application/json"
        result = self.session.post(url, body)
        result.raise_for_status()

    def get_cashbox_settings_json(self) -> dict:
        return self.get_as_json(self.settings_url)

    def get_shifts_json(self) -> dict:
        return self.get_as_json(self.shift_url)

    def get_service_info_json(self) -> dict:
        return self.get_as_json(self.service_info_url)

    def post_cashbox_settings(self, settings: dict, backend: bool = True) -> None:
        self.post(self.backend_settings_url if backend else self.app_settings_url, json.dumps(settings))

    def post_token(self, token: str):
        self.post(self.reset_token_url, json.dumps({"Token": token}))
