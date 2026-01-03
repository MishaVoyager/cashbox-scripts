from cashbox_helpers.cashbox_config import change_stage_in_config, STAGES
from helpers.inn_generator import get_random_inn_ul, get_random_inn_fl

try:
    import requests
    import pyperclip
    import keyboard
except ImportError or ModuleNotFoundError:
    import sys
    from helpers.python_helpers import install_pip, install_requirements_from_file

    install_pip()
    install_requirements_from_file()
    input("\nУстановились недостающие библиотеки. Пожалуйста, перезапустите скрипты\n")
    sys.exit()

import base64
import datetime
import json
import os
import random
import uuid

from cashbox_helpers.cashbox_backend import CashboxBackend, flip_settings, get_org_infos
from cashbox_helpers.cashbox_db import DB
from cashbox_helpers.cashbox_win_helpers import stop_cashbox_service, start_cashbox_service, \
    close_sqlite, switch_to_cashbox_window, stop_cashbot_service, start_cashbot_service, rerun_cashbox_service
from cashbox_helpers.cashbox_info import CashboxInfo
from cashbox_helpers.ui_tests_templates import gen_win_steps, win_scenario_template, gen_and_steps, \
    and_scenario_template
from helpers.console_helpers import input_number, ask_option_number_from_one, ask_option_numbers_from_one, \
    try_ask_option_number
from helpers.hotconsole import Runner, Hotstring, Command, RunMode, HotkeySettings
from helpers.random_helpers import gen_random_string
from helpers.win_helpers import delete_folder, \
    kill_process_by_name, rerun_as_admin, set_english_layout
from market_warnings import make_service_info_with_critical_error, create_document_for_warning
from scanner import ScanMode, paste_mark_in_scanner_mode, get_mark_for
from set_hardware import set_legalentity_ids_in_products, change_hardware_settings


def change_staging(option_number):
    cashbox = CashboxInfo()
    if cashbox.config_path == "":
        return "Касса не установлена!"
    elif cashbox.cashbox_id == "":
        return "Касса не активирована!"
    stop_cashbox_service()
    stage_address = STAGES[option_number - 1]
    change_stage_in_config(cashbox.config_path, stage_address)
    start_cashbox_service()
    print("\nТеперь адрес стейджа: " + stage_address + "\n")


SetStage = Command(
    name="stage",
    description="Выбрать стейдж для кассы",
    execute=change_staging,
    hotkey="alt+ctrl+0",
    options=STAGES
)


def turn_service(option_number):
    cashbox = CashboxInfo()
    if option_number in [1, 2, 3] and cashbox.config_path == "":
        return "Касса не установлена!"
    if option_number == 1:
        start_cashbox_service()
        print("\nВы запустили службу SKBKontur.Cashbox")
    elif option_number == 2:
        stop_cashbox_service()
        print("\nВы остановили службу SKBKontur.Cashbox")
    elif option_number == 3:
        rerun_cashbox_service()
        print("\nВы перезапустили службу SKBKontur.Cashbox")
    elif option_number == 4:
        start_cashbot_service()
        print("\nВы запустили службу Kontur.Cashbot")
    elif option_number == 5:
        stop_cashbot_service()
        print("\nВы остановили службу Kontur.Cashbot")
    else:
        return "Нет такого варианта"


TurnService = Command(
    name="turn",
    description="Отключить или включить службу",
    execute=turn_service,
    hotkey="alt+ctrl+5",
    options=[
        "Включить службу кассы",
        "Выключить службу кассы",
        "Перезапустить службу кассы",
        "Включить службу Кассового агента",
        "Выключить службу Кассового агента"
    ]
)


def get_cashbox_id(option_number=None):
    cashbox = CashboxInfo()
    if cashbox.config_path == "":
        return "Касса не установлена!"
    table_style = "{0:<10} \t{1:<40}"
    print(table_style.format("Адрес БД", cashbox.db_path))
    print(table_style.format("Адрес конфига", cashbox.config_path))
    print(table_style.format("Стейдж", cashbox.backend_url))
    print(table_style.format("CashboxId", cashbox.cashbox_id))
    pyperclip.copy(cashbox.cashbox_id)
    print(f"\nCashboxId - сохранен в ваш буфер")


GetCashboxId = Command(
    name="getid",
    description="Скопировать cashboxId в буфер",
    execute=get_cashbox_id,
    hotkey="alt+ctrl+i"
)


def delete_folder_cmd(option_number):
    cashbox = CashboxInfo()
    if cashbox.config_path != "":
        stop_cashbox_service()
    close_sqlite()
    if option_number == 1:
        delete_folder(os.path.join(cashbox.cashbox_path, "db"))
        print("\nБД кассы удалена")
    elif option_number == 2:
        delete_folder(os.path.join(cashbox.cashbox_path, "bin"))
        print("\nПриложение кассы удалено")
    elif option_number == 3:
        delete_folder(os.path.join(cashbox.cashbox_path, "db"))
        delete_folder(os.path.join(cashbox.cashbox_path, "bin"))
        print("\nУдалены и БД и Касса")


DeleteFolder = Command(
    name="del",
    description="Удалить папку с содержимым",
    execute=delete_folder_cmd,
    hotkey="alt+ctrl+d",
    options=[
        "Удалить только БД",
        "Удалить только Кассу",
        "Удалить и Кассу и БД"
    ]
)


def gen_token_cmd(option_number=None):
    cashbox = CashboxInfo()
    if cashbox.config_path == "":
        return "Касса не установлена!"
    elif cashbox.cashbox_id == "":
        return "Касса не активирована!"
    token = str(random.randrange(11111111, 99999999))
    with CashboxBackend(cashbox.backend_url, cashbox.cashbox_id) as cs:
        cs.post_token(token)
    pyperclip.copy(f"{token}")
    print(f"\nТокен: {token}\n")
    print(f"В вашем буфере обмена - новый токен для кассы: \n{cashbox.cashbox_id}")


GenToken = Command(
    name="token",
    description="Сгенерировать токен для кассы",
    execute=gen_token_cmd,
    hotkey="alt+ctrl+t"
)


def generator(option_number):
    if option_number == 1:
        guid = str(uuid.uuid4())
        pyperclip.copy(guid)
        print(f"В вашем буфере - guid: \n{guid}")
    elif option_number == 2:
        length = input_number("Сколько символов сгенерировать?")
        lorem_ipsum = gen_random_string(int(length))
        pyperclip.copy(lorem_ipsum)
        print(f"\nВ вашем буфере - строка из {length} символов: \n{lorem_ipsum}")
    elif option_number == 3:
        inn = get_random_inn_ul()
        pyperclip.copy(inn)
        print(f"\nВ вашем буфере - ИНН юрлица: \n{inn}")
    elif option_number == 4:
        inn = get_random_inn_fl()
        pyperclip.copy(inn)
        print(f"\nВ вашем буфере - ИНН ИП: \n{inn}")
    elif option_number == 5:
        current_time = str(datetime.datetime.now())
        pyperclip.copy(current_time)
        print(f"\nВ вашем буфере - текущие дата-время: {current_time}")
    elif option_number == 6:
        message = input("\r\nВставьте строку:\r\n").strip()
        message_bytes = message.encode('utf-8')
        base64_bytes = base64.b64encode(message_bytes)
        base64_message = base64_bytes.decode('utf-8')
        pyperclip.copy(base64_message)
        print(f"\nВ вашем буфере - закодированная строка: {base64_message}")
    elif option_number == 7:
        message = input("\r\nВставьте закодированную строку:\r\n").strip()
        base64_bytes = base64.b64decode(message)
        base64_message = base64_bytes.decode('utf-8')
        pyperclip.copy(base64_message)
        print(f"\nВ вашем буфере - декодированная строка: {base64_message}")


Generator = Command(
    name="gen",
    description="Сгенерировать гуид, строку, ИНН...",
    execute=generator,
    hotkey="alt+ctrl+g",
    options=[
        "Создать guid",
        "Создать строку произвольной длины",
        "Создать ИНН юрлица",
        "Создать ИНН ИП",
        "Вывести текущее дату-время",
        "Закодировать строку в base64",
        "Раскодировать строку из base64"
    ]
)


def set_shift_duration(option_number=None):
    cashbox = CashboxInfo()
    if cashbox.config_path == "":
        return "Касса не установлена!"
    elif cashbox.cashbox_id == "":
        return "Касса не активирована!"
    duration = input_number("Укажите нужную длительность смены в часах")
    with DB(cashbox.db_path) as db:
        shift = json.loads(db.get_last_shift())
        shift["openInfo"]["openDateTime"] = str(datetime.datetime.now() - datetime.timedelta(hours=int(duration)))
        db.update_last_shift(json.dumps(shift))
    print(f"\nДлительность текущей смены = {duration}")


SetShiftDuration = Command(
    name="shift",
    description="Установить длительность смены в часах",
    execute=set_shift_duration,
    hotkey="alt+ctrl+8"
)


def unreg_last_order(option_number=None):
    cashbox = CashboxInfo()
    if cashbox.config_path == "":
        return "Касса не установлена!"
    elif cashbox.cashbox_id == "":
        return "Касса не активирована!"
    with DB(cashbox.db_path) as db:
        (content, order_id) = db.get_last_order_with_id()
        order = json.loads(content)
        order = make_order_unsuccessful(order)
        db.update_order(json.dumps(order), order_id)
    print(
        f"Последний заказ продажи стал незареганным. \nОн на сумму = {order['totalSum']}. "
        f"Его номер = {order['number']}"
    )


def make_order_unsuccessful(order: dict) -> dict:
    for info in order["registrationInfo"]:
        info["kkmRegistrationStatus"] = "Error"
        info["type"] = "NoKkmRegistrationInfo"
        if "fiscalInfo" in info:
            del info["fiscalInfo"]
    order["relations"] = []
    return order


UnregLastOrder = Command(
    name="unreg",
    description="Сделать последнему чеку статус = Error",
    execute=unreg_last_order,
    hotkey="alt+ctrl+e"
)


def flip_settings_cmd(option_number):
    cashbox = CashboxInfo()
    if cashbox.config_path == "":
        return "Касса не установлена!"
    settings = ["moveRemainsToNextShift", "prepaidEnabled", "alcoCateringEnabled", "allowNonFiscalMode"]
    settings_name = settings[option_number - 1]
    with CashboxBackend(cashbox.backend_url, cashbox.cashbox_id) as cs:
        settings = cs.get_cashbox_settings_json()
        flipped_settings = flip_settings(settings, settings_name)
        cs.post_cashbox_settings(flipped_settings)
    print(f'Настройка {settings_name} теперь = {settings["settings"]["backendSettings"][settings_name]}')


FlipSettings = Command(
    name="settings",
    description="Изменить булеву настройку",
    execute=flip_settings_cmd,
    hotkey="alt+ctrl+f",
    options=[
        "Перенос остатков налички на следующую смену",
        "Предоплата",
        "Работа с алкоголем по-общепитному",
        "Нефискальный режим"
    ]
)


def set_hardware_settings(option_number=None):
    cashbox = CashboxInfo()
    if cashbox.config_path == "":
        return "Касса не установлена!"
    elif cashbox.cashbox_id == "":
        return "Касса не активирована!"
    KKMs = ["None", "Atol", "VikiPrint", "Shtrih", "Mspos", "Armax"]
    terminals = ["None", "External", "Inpas", "Ingenico", "Sberbank"]
    kkm_message = """\nУкажите 1 номер для 1ЮЛ или 2 номера - для 2ЮЛ.
Например, 3 4 - это Вики для ИНН 6699000000 и Штрих для 992570272700"""
    terminal_message = "\nУкажите 1 номер для 1ЮЛ или 2 номера - для 2ЮЛ"
    kkm_numbers = ask_option_numbers_from_one(KKMs, kkm_message)
    terminal_numbers = ask_option_numbers_from_one(terminals, terminal_message)
    if len(kkm_numbers) != len(terminal_numbers):
        raise ValueError("Количество ККТ и терминалов должно быть одинаковым")
    stop_cashbox_service()

    kkms = [KKMs[x - 1] for x in kkm_numbers]
    terminals = [terminals[x - 1] for x in terminal_numbers]
    legal_entity_ids = change_hardware_settings(kkms, terminals, cashbox.backend_url, cashbox.cashbox_id)
    set_legalentity_ids_in_products(cashbox.db_path, legal_entity_ids)
    start_cashbox_service()
    print(f"\nВаши ККТ: {', '.join(kkms)}\nВаши терминалы: {', '.join(terminals)}")


SetHardwareSettings = Command(
    name="kkms",
    description="Выбрать 1-2 ККТ и терминала",
    execute=set_hardware_settings,
    hotkey="alt+ctrl+k"
)


def use_scanner(option_number=None):
    mode = ScanMode.get_name_from_option_number(option_number)
    mark = get_mark_for(mode)
    switch_to_cashbox_window()
    mark = paste_mark_in_scanner_mode(mark)
    pyperclip.copy(mark)
    print(f"\r\nВы вставили код маркировки, и он в вашем буфере:\r\n{mark}")


UseScanner = Command(
    name="scanner",
    description="Отсканировать код маркировки",
    execute=use_scanner,
    hotkey="alt+ctrl+s",
    options=ScanMode.get_values()
)


def gen_warnings(option_number):
    cashbox = CashboxInfo()
    if cashbox.config_path == "":
        return "Касса не установлена!"
    elif cashbox.cashbox_id == "":
        return "Касса не активирована!"
    org_infos = get_org_infos(cashbox.backend_url, cashbox.cashbox_id)
    document_with_error = create_document_for_warning(option_number, org_infos, cashbox)
    print(document_with_error)
    input("\nТеперь синхронизируйтесь. Нажмите Enter, чтобы переключиться на Кассу\n")
    switch_to_cashbox_window()


GenWarnings = Command(
    name="warnings",
    description="Сгенерировать файлы для ворнингов в Маркете",
    execute=gen_warnings,
    hotkey="alt+ctrl+w",
    options=["CriticalError", "FnExpired", "FnExpiring", "StalledDocs", "NoConnection", "Пофиксить все ошибки"],
    options_message="Что эмулируем?"
)


def gen_documents(option_number=None):
    cashbox = CashboxInfo()
    if cashbox.config_path == "":
        return "Касса не установлена!"
    elif cashbox.cashbox_id == "":
        return "Касса не активирована!"
    document_type = "serviceInfo"
    documents_amount = input_number(
        f"\nСейчас сформируем и положим в таблицу SyncData {document_type}. Сколько штук?\n\n"
    )
    org_infos = get_org_infos(cashbox.backend_url, cashbox.cashbox_id)
    service_info = make_service_info_with_critical_error(True, org_infos)
    with DB(cashbox.db_path) as db:
        for i in range(0, documents_amount):
            db.insert_dto_to_sync_data(i, "ServiceInfoDto", service_info)
    print(f"\nВ SyncData появилось {documents_amount} {document_type}")
    print("\nТеперь надо синхронизироваться!")


GenDocuments = Command(
    name="documents",
    description="Сгенерировать N serviceInfo",
    execute=gen_documents,
    hotkey="alt+ctrl+l"
)


def kill_processes(option_number):
    if option_number == 1:
        kill_process_by_name("SKBKontur.Cashbox.UIRunne")
        kill_process_by_name("SKBKontur.Cashbox.Cashbox")
    elif option_number == 2:
        kill_process_by_name("chrome.exe")
    elif option_number == 3:
        process_name = input("\nВведите название процесса - как в tasklist:\n\n").strip()
        kill_process_by_name(process_name)
    else:
        return "Нет такого варианта"
    print("\nПроцессы успешно убиты")


KillProcesses = Command(
    name="kill",
    description="Убить процессы определенного приложения",
    execute=kill_processes,
    hotkey="alt+ctrl+p",
    options=["Процессы кассы", "Процессы хрома", "Сам напишу название"],
    options_message="Что убиваем?"
)


def create_scenario(option_number):
    text = pyperclip.paste().split("\r\n")
    result = ""
    if option_number == 1:
        result = gen_win_steps(text)
    elif option_number == 2:
        result = win_scenario_template(text)
    elif option_number == 3:
        result = gen_and_steps(text)
    elif option_number == 4:
        result = and_scenario_template(text)
    elif option_number == 5:
        result = ",\r\n".join(f"\"{line}\"" for line in text if line.strip() != "")
    print(f"Результат уже в вашем буфере обмена: \n\n{result}")
    pyperclip.copy(result)


CreateScenario = Command(
    name="scenario",
    description="Пункты из буфера обмена сделать сценарием",
    execute=create_scenario,
    hotkey="alt+ctrl+u",
    options=["Шаги для винды", "Сценарий для винды", "Шаги для андроида", "Сценарий для андроида", "Список в кавычках"],
    options_message="Что сделать из текста в вашем буфере обмена?"
)

HOTSTRINGS = [
    Hotstring("adm1", "Админка Маркета-1", "https://market.testkontur.ru/AdminTools"),
    Hotstring("adm2", "Админка Маркета-2", "https://market-dev.testkontur.ru/AdminTools"),
    Hotstring("adm3", "Админка Маркета-3", "https://market-staging-3.testkontur.ru/AdminTools"),
    Hotstring("adm4", "Админка Маркета-3", "https://market-testing-1.testkontur.ru/AdminTools"),
    Hotstring("adm5", "Админка Маркета-3", "https://market-testing-2.testkontur.ru/AdminTools"),
    Hotstring("adm6", "Админка Маркета-3", "https://market-testing-3.testkontur.ru/AdminTools"),
    Hotstring("csadm1", "Админка КС-1", "https://market.testkontur.ru/cashboxApi/admin/web/cashbox/"),
    Hotstring("csadm2", "Админка КС-2", "https://market-dev.testkontur.ru/cashboxApi/admin/web/cashbox/"),
    Hotstring("csadm3", "Админка КС-3", "https://market-staging-3.testkontur.ru/cashboxApi/admin/web/cashbox/"),
    Hotstring("csadm4", "Админка КС-3", "https://market-testing-1.testkontur.ru/cashboxApi/admin/web/cashbox/"),
    Hotstring("csadm5", "Админка КС-3", "https://market-testing-2.testkontur.ru/cashboxApi/admin/web/cashbox/"),
    Hotstring("csadm6", "Админка КС-3", "https://market-testing-3.testkontur.ru/cashboxApi/admin/web/cashbox/"),
    Hotstring("scrdoc", "Дока по скриптам", "https://git.skbkontur.ru/alco/CashboxTestersTools"),
]


def main():
    print("""Кассовые скрипты к вашим услугам! 
Если столкнулись со сложностями или есть идеи, пишите сюда:
https://staff.skbkontur.ru/survey/6782189db75db35e252a1346\n""")

    start_message = "В каком режиме запустить приложение?"
    start_options = ["Режим горячих клавиш", "Консольный режим"]
    while True:
        option = try_ask_option_number(start_options, start_message)
        wrong_option = option == -1 or option < 1 or option > len(start_options)
        if not wrong_option:
            break

    mode = RunMode(option)

    commands = [
        TurnService,
        SetStage,
        GetCashboxId,
        DeleteFolder,
        SetShiftDuration,
        UnregLastOrder,
        FlipSettings,
        GenToken,
        Generator,
        SetHardwareSettings,
        UseScanner,
        GenWarnings,
        GenDocuments,
        KillProcesses,
        CreateScenario
    ]

    runner = Runner(
        title="CashboxScripts",
        commands=commands,
        hotstrings=HOTSTRINGS,
        help_hotkey="alt+ctrl+h",
        console_mode_hotkey="alt+ctrl+q"
    )
    runner.run(mode, settings=HotkeySettings(switch_to_console_to_ask_option=True))


if __name__ == "__main__":
    rerun_as_admin()
    set_english_layout()
    main()
