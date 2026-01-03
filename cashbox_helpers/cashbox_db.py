import json
import sqlite3
from typing import Tuple, List


class DB:
    def __init__(self, db_path: str):
        self.db_path = db_path

    def __enter__(self):
        self.connection = sqlite3.connect(self.db_path)
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.connection.close()

    def query(self, query: str):
        """Базовый метод для SELECT-запросов"""
        if query.split()[0].lower() != "select":
            raise sqlite3.OperationalError(f"Запрос на чтение начинается не с Select: {query}")
        cur = self.connection.cursor()
        cur.execute(query)
        return cur.fetchall()

    def command(self, query: str):
        """Базовый метод для запросов, которые меняют данные"""
        if query.split()[0].lower() not in ["insert", "update", "delete"]:
            raise sqlite3.OperationalError(f"Запрос на вставку начинается не с Insert: {query}")
        cur = self.connection.cursor()
        cur.execute(query)
        self.connection.commit()

    def get_app_settings_json(self):
        settings = self.query(f"SELECT AppSettingsContent FROM CashboxSettings")[0][0]
        return json.loads(settings)

    def set_app_settings(self, app_settings):
        self.command(f"UPDATE 'CashboxSettings' SET AppSettingsContent = '{app_settings}' WHERE Id == '1'")

    def update_app_settings_version(self):
        version = self.query(f"SELECT AppSettingsLocalVersionLatest FROM CashboxSettings")[0][0]
        version += 1
        self.command(f"UPDATE 'CashboxSettings' SET AppSettingsLocalVersionLatest= '{version}' WHERE Id == '1'")

    def insert_sync_data(self, number: int, dto_name: str, content: str) -> None:
        query = f"INSERT INTO SyncData (Id, Type, Content) VALUES ({number}, '{dto_name}', '{content}');"
        self.command(query)

    def get_orders_with_ids(self) -> list[Tuple[str, str]]:
        order_table = self.query("SELECT * FROM 'Order'")
        return [(row[5], row[0]) for row in order_table]

    def update_order(self, content: str, order_id: str):
        self.command(f"UPDATE 'Order' SET Content = '{content}' WHERE Id == '{order_id}'")

    def get_products_with_ids(self) -> list[Tuple[dict, str]]:
        product_table = self.query("SELECT * FROM Product")
        return [(json.loads(row[2]), row[0]) for row in product_table]

    def update_products_with_ids(self, products_with_ids: List[Tuple[dict, str]]):
        for product_with_id in products_with_ids:
            query = f"UPDATE Product SET Content = '{json.dumps(product_with_id[0])}' WHERE Id == {product_with_id[1]}"
            self.command(query)

    def get_last_shift(self) -> str:
        shifts = self.query("SELECT Content FROM shift WHERE Number == (SELECT Max(Number) FROM shift)")
        return shifts[0][0]

    def update_last_shift(self, content: str):
        self.command(f"UPDATE shift SET Content = '{content}' WHERE Number == (SELECT MAX(Number) FROM shift)")

    def get_cashbox_id(self) -> str:
        states = self.query("select * FROM CashboxState")
        return states[0][1]

    def get_last_order_with_id(self) -> Tuple[str, str]:
        orders_with_ids = self.get_orders_with_ids()
        result = None
        for i in range(len(orders_with_ids) - 1, -1, -1):
            (content, order_id) = orders_with_ids[i]
            if json.loads(content)["direction"] == "Sale":
                result = (content, order_id)
                break
        if result is None:
            raise Exception("Нет ни одного чека продажи")
        return result
