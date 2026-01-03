from helpers.win_helpers import switch_to_window, kill_process_by_name, try_stop_service, try_start_service, \
    try_rerun_service

CASHBOX_SERVICE_NAME = "SKBKontur.Cashbox"
CASHBOT_SERVICE_NAME = "Kontur.Cashbot"
CASHBOX_PROCESS_NAME = "SKBKontur.Cashbox.Cashbox"
UI_RUNNER_PROCESS_NAME = "SKBKontur.Cashbox.UIRunne"
SQLITE_PROCESS_NAME = "DB Browser for SQLite.exe"


def switch_to_cashbox_window():
    switch_to_window("Контур.Маркет касса")


def start_cashbox_service():
    try_start_service(CASHBOX_SERVICE_NAME)


def stop_cashbox_service() -> object:
    if try_stop_service(CASHBOX_SERVICE_NAME):
        return
    _hard_stop_cashbox_service()
    return try_stop_service(CASHBOX_SERVICE_NAME)


def rerun_cashbox_service():
    return try_rerun_service(CASHBOX_SERVICE_NAME)


def _hard_stop_cashbox_service():
    kill_process_by_name(UI_RUNNER_PROCESS_NAME)
    kill_process_by_name(CASHBOX_PROCESS_NAME)


def close_sqlite():
    kill_process_by_name(SQLITE_PROCESS_NAME)


def stop_cashbot_service():
    return try_stop_service(CASHBOT_SERVICE_NAME)


def start_cashbot_service():
    return try_start_service(CASHBOT_SERVICE_NAME)
