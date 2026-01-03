import random
from typing import Tuple, List

from cashbox_helpers.cashbox_backend import get_org_infos, CashboxBackend
from cashbox_helpers.cashbox_db import DB


def set_legalentity_ids_in_products(db_path: str, le: List[str]):
    """Проставляет всем товарам первый legalEntityId, а одному рандомному - второй, если он есть"""
    with DB(db_path) as db:
        products_with_ids = db.get_products_with_ids()
        if len(products_with_ids) == 0:
            return
        for product_with_id in products_with_ids:
            product_with_id[0]["legalEntityId"] = le[0]
        if len(le) > 1:
            random_index = random.randrange(0, len(products_with_ids) - 1)
            products_with_ids[random_index][0]["legalEntityId"] = le[1]
            print(f"Название товара для второго ЮЛ: {products_with_ids[random_index][0]['name']}")
        db.update_products_with_ids(products_with_ids)


def change_hardware_settings(kkms: List, terminals: List, backend_url: str, cashbox_id: str) -> list[str]:
    legal_entities = get_legal_entites_for_certain_ul_amount(backend_url, cashbox_id, len(kkms) == 2)
    with CashboxBackend(backend_url, cashbox_id) as cs:
        settings = cs.get_cashbox_settings_json()
        backend_settings = {"settings": settings["settings"]["backendSettings"]}
        backend_settings["settings"]["legalEntities"] = legal_entities
        backend_settings["previousVersion"] = settings["versions"]["backendVersion"]
        cs.post_cashbox_settings(backend_settings, True)
        le_ids = [i["legalEntityId"] for i in legal_entities]

        kkm_settings, terminal_settings = create_kkm_and_terminal_settings(kkms, terminals, le_ids)

        app_settings = {"settings": settings["settings"]["appSettings"]}
        app_settings["settings"]["hardwareSettings"]["kkmSettings"] = kkm_settings
        app_settings["settings"]["hardwareSettings"]["cardTerminalSettings"] = terminal_settings
        app_settings["previousVersion"] = settings["versions"]["appVersion"]
        cs.post_cashbox_settings(app_settings, False)
        return le_ids


def create_kkm_and_terminal_settings(kkms: List, terminals: List, le_ids: List) -> Tuple[List[dict], List[dict]]:
    kkm_settings = []
    terminal_settings = []
    for i in range(len(le_ids)):
        kkm_settings.append(
            {"kkmProtocol": f"{kkms[i]}", "allowOfdTransportConfiguration": True, "legalEntityId": le_ids[i]}
        )
        terminal_settings.append(
            {"cardTerminalProtocol": terminals[i], "legalEntityId": le_ids[i], "merchantId": None}
        )
    return kkm_settings, terminal_settings


def get_legal_entites_for_certain_ul_amount(
        backend_url: str,
        cashbox_id: str,
        two_ul: bool,
        first_inn: str = "6699000000",
        second_inn: str = "992570272700",
        second_legal_entity_id: str = "617f5b99-9dd0-4e84-a0fb-35d23890de9c"
) -> list[dict]:
    org_infos = get_org_infos(backend_url, cashbox_id)
    legal_entities = [i.model_dump() for i in org_infos]
    legal_entities[0]["inn"] = first_inn
    if len(legal_entities) == 1 and two_ul:
        legal_entities.append({"legalEntityId": second_legal_entity_id, "inn": second_inn, "kpp": "", "name": "ИП"})
    elif len(legal_entities) == 2 and two_ul:
        legal_entities[1]["inn"] = second_inn
    elif len(legal_entities) == 2 and not two_ul:
        legal_entities.pop(1)
    return legal_entities
