import json
import os
from sqlite3 import OperationalError
from typing import Optional

from pydantic import BaseModel

from cashbox_helpers.cashbox_db import DB


class OrgInfo(BaseModel):
    legalEntityId: str
    inn: str
    kpp: str = ""
    name: str = ""


class CashboxInfo:
    cashbox_path: str
    db_path: str
    config_path: str
    backend_url: str
    cashbox_id: str

    def __init__(
            self,
            cashbox_path: Optional[str] = None,
            db_path: Optional[str] = None,
            config_path: Optional[str] = None,
            backend_url: Optional[str] = None,
            cashbox_id: Optional[str] = None
    ):
        self.cashbox_path = cashbox_path or CashboxInfo.find_cashbox_path()
        self.db_path = db_path or CashboxInfo.get_db_path(self.cashbox_path)
        self.config_path = config_path or CashboxInfo.find_config_path(self.cashbox_path)
        self.backend_url = backend_url or CashboxInfo.get_backend_url_from_config(self.config_path)
        self.cashbox_id = cashbox_id or CashboxInfo.get_cashbox_id(self.db_path)

    @classmethod
    def find_cashbox_path(cls) -> str:
        locations = [
            "C:/Program Files/SKBKontur/Cashbox",
            "D:/Program Files/SKBKontur/Cashbox",
            "C:/Program Files (x86)/SKBKontur/Cashbox",
            "D:/Program Files (x86)/SKBKontur/Cashbox"
        ]
        for location in locations:
            if os.path.isdir(location):
                return location
        return ""

    @classmethod
    def get_db_path(cls, cashbox_path: str) -> str:
        db_path = os.path.join(cashbox_path, "db", "db.db")
        if not os.path.exists(db_path):
            return ""
        return db_path

    @classmethod
    def find_config_path(cls, cashbox_path: str) -> str:
        bin_address = os.path.join(cashbox_path, "bin")
        config_path = ""
        for root, dirs, _ in os.walk(bin_address):
            config_path = os.path.join(root, dirs[-1], "cashboxService.config.json")
            break
        return config_path

    @classmethod
    def get_backend_url_from_config(cls, config_path: str) -> str:
        if config_path == "":
            return ""
        with open(config_path, "r", encoding="utf-8") as file:
            raw = file.read()
            url = json.loads(raw)["settings"][0]["cashboxBackendUrl"]
            return url[:-1] if url[-1] == "/" else url

    @classmethod
    def get_cashbox_id(cls, db_path: str) -> str:
        try:
            with DB(db_path) as db:
                return db.get_cashbox_id()
        except OperationalError:
            return ""
