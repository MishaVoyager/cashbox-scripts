import datetime
import json
import sys
import uuid
from typing import List

from cashbox_helpers.cashbox_backend import get_org_infos
from cashbox_helpers.cashbox_db import DB
from cashbox_helpers.cashbox_info import CashboxInfo, OrgInfo
from cashbox_helpers.docs_for_warnings import get_service_info_one_ul, get_service_info_two_ul, get_shift_two_ul, \
    get_shift_one_ul
from helpers.console_helpers import try_ask_option_number
from helpers.win_helpers import rerun_as_admin


def main():
    print("""Генератор ворнингов к вашим услугам! 
Если столкнулись со сложностями или есть идеи, пишите сюда:
https://staff.skbkontur.ru/survey/6782189db75db35e252a1346\n""")

    print("""\nВ Маркете ворнинги появляются на основе данных с Кассы (из таблицы SyncData). 
Т.е. касса должна быть установлена и активирована""")
    options = [
        "CriticalError",
        "FnExpired",
        "FnExpiring",
        "StalledDocs",
        "NoConnection",
        "Пофиксить все ошибки",
        "Выйти"]
    while True:
        option = try_ask_option_number(options, "Что сделать?")
        if option == -1:
            continue
        elif option == 7:
            print("\nСпасибо, что воспользовались скриптами :)\n")
            sys.exit()
        else:
            cashbox = CashboxInfo()
            if cashbox.config_path == "":
                print("\nКасса не установлена!")
                continue
            elif cashbox.cashbox_id == "":
                print("\nКасса не активирована!")
                continue
            org_infos = get_org_infos(cashbox.backend_url, cashbox.cashbox_id)
            create_document_for_warning(option, org_infos, cashbox)
        input("\nСинхронизируйтесь на Кассе, затем нажмите Enter в консоли\n")


def create_document_for_warning(option: int, org_infos: list[OrgInfo], cashbox: CashboxInfo):
    document_with_error = None
    dto = None
    if option == 1:
        dto = "ServiceInfoDto"
        document_with_error = make_service_info_with_critical_error(False, org_infos)
    elif option == 2:
        dto = "ServiceInfoDto"
        document_with_error = make_service_info_with_fn_expired(-30, org_infos)
    elif option == 3:
        dto = "ServiceInfoDto"
        document_with_error = make_service_info_with_fn_expired(3, org_infos)
    elif option == 4:
        dto = "ShiftDto"
        document_with_error = make_shift_with_stalled_info(-50, False, org_infos)
    elif option == 5:
        dto = "ShiftDto"
        document_with_error = make_shift_with_stalled_info(-50, True, org_infos, True)
    elif option == 6:
        service_info = make_service_info_with_fn_expired(40, org_infos)
        shift = make_shift_with_stalled_info(-50, True, org_infos)
        service_info_2 = make_service_info_with_critical_error(True, org_infos)
        with DB(cashbox.db_path) as db:
            db.insert_sync_data(1, "ServiceInfoDto", service_info)
            db.insert_sync_data(3, "ShiftDto", shift)
            db.insert_sync_data(2, "ServiceInfoDto", service_info_2)
    if document_with_error and dto:
        with DB(cashbox.db_path) as db:
            db.insert_sync_data(1, dto, document_with_error)
        return document_with_error
    return ""


def make_service_info_with_critical_error(fix_warning: bool, org_infos: List[OrgInfo]) -> str:
    service_info = get_service_info_one_ul() if len(org_infos) == 1 else get_service_info_two_ul()
    service_info["timestamp"] = str(datetime.datetime.now())
    for i in range(len(org_infos)):
        service_info["kkmInfo"][i]["fnInfo"]["fnWarnings"] = [] if fix_warning else ["CriticalError"]
        service_info["kkmInfo"][i]["inn"] = org_infos[i].inn
    return json.dumps(service_info)


def make_service_info_with_fn_expired(days_from_now: int, org_infos: List[OrgInfo]) -> str:
    service_info = get_service_info_one_ul() if len(org_infos) == 1 else get_service_info_two_ul()
    expiration_date = str(datetime.datetime.now() + datetime.timedelta(days=days_from_now))
    for i in range(len(org_infos)):
        service_info["kkmInfo"][i]["fnInfo"]["fnExpirationDate"] = expiration_date
        service_info["kkmInfo"][i]["inn"] = org_infos[i].inn
    service_info["timestamp"] = str(datetime.datetime.now())
    return json.dumps(service_info)


def make_shift_with_stalled_info(
        days_from_now: int,
        fix_warning: bool,
        org_infos: List[OrgInfo],
        old_date: bool = False
) -> str:
    shift = get_shift_one_ul() if len(org_infos) == 1 else get_shift_two_ul()
    shift["id"] = str(uuid.uuid4())
    for i in range(len(org_infos)):
        shift = fill_stalled_info(shift, days_from_now, fix_warning, i, org_infos[i].legalEntityId, old_date)
    return json.dumps(shift)


def fill_stalled_info(
        shift: dict,
        days_from_now: int,
        fix_warning: bool,
        ul_number: int,
        legal_entity: str,
        old_date=False
) -> dict:
    date = datetime.datetime.now() + datetime.timedelta(days=-10) if old_date else datetime.datetime.now()
    shift["closeInfo"]["closeShiftLegalEntities"][ul_number]["closeDateTime"] = str(date)
    shift["closeInfo"]["closeShiftLegalEntities"][ul_number]["legalEntityId"] = legal_entity
    shift["closeInfo"]["closeShiftLegalEntities"][ul_number]["closeShiftKkm"]["fiscalInfo"]["documentDate"] = str(
        datetime.datetime.now()
    )
    stalled_doc_date = str(datetime.datetime.now() + datetime.timedelta(days=days_from_now))
    shift["closeInfo"]["closeShiftLegalEntities"][ul_number]["closeShiftKkm"]["fiscalInfo"][
        "fiscalDocumentNumber"
    ] = 254
    ofd_stalled_info = {"firstStalledDocNum": 154, "stalledDocCnt": 101, "firstStalledDocDate": stalled_doc_date}
    shift["closeInfo"]["closeShiftLegalEntities"][ul_number]["closeShiftKkm"]["fiscalInfo"]["ofdStalledInfo"] = (
        None if fix_warning else ofd_stalled_info
    )
    return shift


if __name__ == "__main__":
    rerun_as_admin()
    main()
