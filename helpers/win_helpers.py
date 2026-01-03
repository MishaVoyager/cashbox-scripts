import ctypes
import os
import re
import shutil
import subprocess
import sys
import time
import traceback
from enum import Enum

import keyboard

from helpers.console_helpers import clean_console_input


class ServiceState(Enum):
    """Состояние службы"""

    STOPPED = 1
    RUNNING = 2


def try_rerun_service(service: str, timeout: int = 10) -> bool:
    return change_service_state(ServiceState.STOPPED, service, timeout) and change_service_state(
        ServiceState.RUNNING, service, timeout
    )


def try_stop_service(service: str, timeout: int = 10) -> bool:
    return change_service_state(ServiceState.STOPPED, service, timeout)


def try_start_service(service: str, timeout: int = 10) -> bool:
    return change_service_state(ServiceState.RUNNING, service, timeout)


def change_service_state(target_state: ServiceState, service: str, timeout: int = 10) -> bool:
    if _service_has_target_state(target_state, service):
        return True
    if target_state not in [ServiceState.STOPPED, ServiceState.RUNNING]:
        raise ValueError("Нет такого состояния службы!")
    command = "stop" if target_state == ServiceState.STOPPED else "start"
    try:
        subprocess.check_output(["sc", f"{command}", f"{service}"], shell=True)
    except subprocess.CalledProcessError:
        return False
    for _ in range(timeout):
        time.sleep(1)
        if _service_has_target_state(target_state, service):
            return True
    return False


def _service_has_target_state(target_state: ServiceState, service: str) -> bool:
    output = subprocess.run(["sc", "query", service], capture_output=True, shell=True, check=True).stdout.decode(
        "cp866"
    )
    if target_state == ServiceState.STOPPED:
        return "STOPPED" in output
    elif target_state == ServiceState.RUNNING:
        return "RUNNING" in output
    else:
        raise ValueError("Нет такого состояния службы!")


def delete_folder(file_path: str, retries: int = 5):
    if not os.path.exists(file_path):
        return
    for _ in range(retries):
        try:
            shutil.rmtree(file_path)
        except Exception:
            pass
        time.sleep(1)


def kill_process_by_name(process_name: str) -> bool:
    try:
        output = subprocess.check_output(f"tasklist | findstr \"{process_name}\"", shell=True).decode("cp866")
        pattern = re.compile(r'\d+')
        pid = pattern.findall(output)[0]
        result = subprocess.check_output(["taskkill", "/f", "/t", "/PID", pid], shell=True).decode("cp866")
        print(f"\nУбит процесс {process_name} с pid {pid}")
        return "success" in result.lower()
    except subprocess.CalledProcessError:
        return False


def get_current_console_title() -> str:
    GetConsoleTitle = ctypes.windll.kernel32.GetConsoleTitleW
    GetConsoleTitle.restype = ctypes.c_uint
    buffer_size = 100
    title_buffer = ctypes.create_unicode_buffer(buffer_size)
    GetConsoleTitle(title_buffer, buffer_size)
    return title_buffer.value


switch_script = """import ctypes
import sys

if not ctypes.windll.shell32.IsUserAnAdmin():
    ctypes.windll.shell32.ShellExecuteW(None, 'runas', sys.executable, ' '.join(sys.argv), None, 1)
    exit()

import win32con
import win32gui


def main():
    hwnd = win32gui.FindWindow(None, sys.argv[1])
    if win32gui.IsIconic(hwnd):
        win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
    win32gui.SetForegroundWindow(hwnd)


if __name__ == "__main__":
    main()
"""


def switch_to_console_window():
    """Переключения окна само на себя не работает, поэтому приходится запускать новый скрипт в отдельном окне"""
    console_title = get_current_console_title()
    try:
        import win32gui
        script_window_is_background = win32gui.FindWindow(None, console_title) != win32gui.GetForegroundWindow()
        if script_window_is_background:
            subprocess.call(["python", "-c", switch_script, f'{console_title}'],
                            creationflags=subprocess.CREATE_NEW_CONSOLE)
        clean_console_input()
    except Exception:
        print(traceback.format_exc())
        keyboard.press_and_release("alt + tab")


def switch_to_window(title: str):
    try:
        import win32gui
        import win32con
        hwnd = win32gui.FindWindow(None, title)
        if win32gui.IsIconic(hwnd):
            win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
        win32gui.SetForegroundWindow(hwnd)
    except Exception:
        keyboard.press_and_release("alt + tab")
    finally:
        time.sleep(0.5)


def rerun_as_admin(even_if_admin: bool = False):
    """Перезпускает текущий скрипт из-под админа"""
    if not ctypes.windll.shell32.IsUserAnAdmin() or even_if_admin:
        ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)
        os._exit(1)


def set_english_layout():
    """Выбирает английскую раскладку"""
    import win32api
    win32api.LoadKeyboardLayout("00000409", 1)
