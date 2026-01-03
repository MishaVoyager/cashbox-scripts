import json
import os
import subprocess
import sys
import time
from subprocess import Popen

from cashbox_helpers.cashbox_config import change_kkm_port_in_config, STAGES, change_stage_in_config
from cashbox_helpers.cashbox_db import DB
from cashbox_helpers.cashbox_info import CashboxInfo
from cashbox_helpers.cashbox_win_helpers import start_cashbox_service, stop_cashbox_service
from helpers.console_helpers import try_ask_option_number
from helpers.win_helpers import rerun_as_admin


def call_mocks_exe():
    kkm_mock_path = os.path.join(os.getcwd(), "TestKkm.exe")
    utm_mock_path = os.path.join(os.getcwd(), "TestUtm.exe")
    if not os.path.exists(kkm_mock_path):
        input("В папке не найден мок ККТ\n")
    if not os.path.exists(utm_mock_path):
        input("В папке не найден мок УТМ\n")
    Popen([kkm_mock_path, "-ffd:1.2"], creationflags=subprocess.CREATE_NEW_CONSOLE)
    Popen([utm_mock_path], creationflags=subprocess.CREATE_NEW_CONSOLE)


def write_mock_utm_address(db_path: str, utm_utl: str = "http://localhost:5656"):
    with DB(db_path) as db:
        app_settings = db.get_app_settings_json()
        app_settings["utmUrl"] = utm_utl
        db.set_app_settings(json.dumps(app_settings))


def change_kkm_in_db(db_path: str, kkm_protocol: str = "Atol"):
    with DB(db_path) as db:
        app_settings = db.get_app_settings_json()
        kkm_settings = app_settings["hardwareSettings"]["kkmSettings"]
        for kkm in kkm_settings:
            kkm["kkmProtocol"] = kkm_protocol
        app_settings["hardwareSettings"]["kkmSettings"] = kkm_settings
        db.set_app_settings(json.dumps(app_settings))


def prepare_cashbox_for_work_with_mocks(cashbox: CashboxInfo):
    change_kkm_port_in_config(cashbox.config_path, 5757)
    print("\nВ конфиге кассы прописан fakeKkmPort: 5757\n")
    write_mock_utm_address(cashbox.db_path, "http://localhost:5656")
    print("В БД кассы прописан адрес мока УТМ: http://localhost:5656\n")
    change_kkm_in_db(cashbox.db_path, "Atol")
    print("В БД кассы выбрана ККТ - Atol\n")
    with DB(cashbox.db_path) as db:
        db.update_app_settings_version()
    print("Обновлена версия настроек\n")
    call_mocks_exe()
    time.sleep(2)


def prepare_cashbox_for_work_without_mocks(cashbox: CashboxInfo):
    change_kkm_port_in_config(cashbox.config_path, None)
    print("\nВ конфиге кассы обнулён fakeKkmPort\n")
    change_kkm_in_db(cashbox.db_path, "None")
    print("В БД кассы выбрана ККТ - Без ККТ\n")
    with DB(cashbox.db_path) as db:
        db.update_app_settings_version()
    print("Обновлена версия настроек\n")


def main():
    cashbox = CashboxInfo()
    if cashbox.config_path == "" or cashbox.cashbox_id == "":
        input("Сначала установите и активируйте кассу!\n")
        sys.exit()
    options = ["Запустить кассу с моками", "Запустить кассу без моков", "Изменить стейдж"]
    while True:
        option = try_ask_option_number(options)
        if option == 1:
            stop_cashbox_service()
            prepare_cashbox_for_work_with_mocks(cashbox)
            print("Моки запущены! Они будут работать, пока открыты их консольки")
            start_cashbox_service()
        elif option == 2:
            stop_cashbox_service()
            prepare_cashbox_for_work_without_mocks(cashbox)
            print("Касса снова настроена для работы с реальной ККТ")
            start_cashbox_service()
        elif option == 3:
            stage_option = try_ask_option_number(STAGES)
            stage_address = STAGES[stage_option - 1]
            change_stage_in_config(cashbox.config_path, stage_address)
            print(f"Теперь адрес стейджа: {stage_address}")
        else:
            continue


if __name__ == "__main__":
    rerun_as_admin()
    main()
