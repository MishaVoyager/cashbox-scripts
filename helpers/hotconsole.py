import collections
import ctypes
import subprocess
import time
from dataclasses import field
from enum import Enum
from typing import Callable, List, Optional

import keyboard
from pydantic import BaseModel

from helpers.console_helpers import print_success, print_error, ask_option_number_from_one, clean_console_input, \
    first_symbol_lower
from helpers.win_helpers import rerun_as_admin, switch_to_console_window

Hotstring = collections.namedtuple("Hotstring", ["abbreviation", "description", "string"])


class Command(BaseModel):
    """На основе объектов этого класса создаются горячие клавиши и команды в консоли

    Parameters
    ------------
    name: str
        Короткое название команды используется в консольном режиме
    description: str
        Объяснение, что можно сделать при помощи команды - отображается при ошибках
    execute: Callable
        Собственно команда
    options: List[str]
        Номер опции запрашиваем у пользователя перед выполнением команды
    options_message: str
        Фраза, с которой запрашиваем номер опции
    """

    name: str
    description: str
    execute: Callable[[int | None], str]
    hotkey: Optional[str] = None
    options: List[str] = field(default_factory=list)
    options_message: str = "Введите номер варианта"

    def __post_init__(self):
        if self.options_message == "":
            self.options_message = "Введите номер варианта"

    def __str__(self):
        return f"Название команды: {self.name}, описание: {self.description}"


class RunMode(Enum):
    HOTKEYS = 1
    CONSOLE = 2


class HotkeySettings(BaseModel):
    switch_to_console_to_ask_option: bool = True


class Runner:
    """Инициализирует, запускает и выполняет приложение со скриптами

    Parameters
    ------------
    title: str
        Название окошка консоли со скриптами, по умолчанию Hotconsole Scripts

    Methods
    ------------
    run(hotkeys: List[Hotkey], hotstrings: List[Hotstring] | None = None)
        Единственная функция, которую надо использовать напрямую, запускает приложение
    console_mode(hotkeys: List[Hotkey])
        Запускает приложение в консольном режиме, без горячих клавиш
    def add_hotkey(key: str, command: Command, option_number: int)
        Привязывает горячую клавишу к выполнению команды через Executor
    print_hotkeys(hotkeys: List[Hotkey])
        Выводит список горячих клавиш
    print_commands(commands: List[Command])
        Выводит список команд в консольном режиме
    is_screen_locked()
        Проверяет, заблокирован ли экран
    restart_after_lock
        Перезапускает приложение после блокировки экрана (иначе горячие клавиши перестанут работать)
    """

    def __init__(
            self,
            title: str,
            commands: List[Command],
            hotstrings: List[Hotstring],
            help_hotkey="alt+ctrl+h",
            console_mode_hotkey="alt+ctrl+q"
    ):
        self.title = title
        self.set_title(title)
        self.commands = commands
        self.hotstrings = hotstrings
        self.help_hotkey = help_hotkey
        self.console_mode_hotkey = console_mode_hotkey

    def set_title(self, title):
        ctypes.windll.kernel32.SetConsoleTitleW(title)

    def run(self, mode: RunMode, settings: HotkeySettings):
        if mode is RunMode.CONSOLE:
            self.console_mode(self.commands)
        else:
            self.hotkey_mode(self.commands, self.hotstrings, settings.switch_to_console_to_ask_option)
        self.restart_after_lock()

    def hotkey_mode(self, commands: List[Command], hotstrings: List[Hotstring], switch_to_console_to_ask_option: bool):
        print_success("Горячие клавиши готовы!")
        for command in commands:
            self.add_hotkey(command.hotkey, command, switch_to_console_to_ask_option)
        for hotstring in hotstrings:
            keyboard.add_abbreviation(hotstring.abbreviation, hotstring.string)
        keyboard.add_hotkey(self.help_hotkey, lambda: self.print_hotkeys(commands))
        keyboard.add_hotkey(self.console_mode_hotkey, lambda: self.console_mode(commands))
        self.print_hotkeys(commands)

    def add_hotkey(self, key: str, command: Command, switch_to_console_to_ask_option: bool):
        """Добавляем горячую клавишу на команду с определенными параметрами"""
        keyboard.add_hotkey(key, lambda: self.try_execute(command, switch_to_console_to_ask_option))

    def console_mode(self, commands: List[Command]):
        """Запускаем скрипты в консольном режиме, без горячих клавиш"""
        clean_console_input()
        print_success("Консольные команды ждут вас!")
        commands_names = {command.name: command for command in commands}
        while True:
            self.print_commands(commands)
            args = input().strip().split()
            if len(args) == 0:
                continue
            try:
                if args[0] == 'exit':
                    rerun_as_admin(True)
                if len(args) == 1:
                    self.try_execute(commands_names[args[0]], False)
                else:
                    print_error("У команды есть лишние аргументы")
            except KeyError:
                print_error("Команда не найдена")
            except ValueError:
                print_error("Номер опции должен быть числом")

    @staticmethod
    def try_execute(
            command: Command,
            switch_to_console_to_ask_option: bool
    ):
        keyboard.stash_state()
        option_number = None
        try:
            if command.options:
                if switch_to_console_to_ask_option:
                    clean_console_input()
                    switch_to_console_window()
                option_number = ask_option_number_from_one(command.options, command.options_message)
            error_message = command.execute(option_number)
            if error_message is not None and error_message != "":
                print_error(
                    f"Не удалось {first_symbol_lower(command.description)}: {first_symbol_lower(error_message)}"
                )
            else:
                print_success()
        except (TypeError, ValueError):
            print_error("Некорректный номер опции")
        finally:
            keyboard.stash_state()

    def print_hotkeys(self, commands: List[Command]):
        """Выводим список горячих клавиш в режиме горячих клавиш"""
        table_style = "{0:<8} \t{1:<40}"
        print(table_style.format("Комбо", "Описание команды"))
        print()
        for command in commands:
            print(table_style.format(command.hotkey, command.description))
        print(table_style.format(self.help_hotkey, "Вывести список горячих клавиш в консоль"))
        print()
        print(table_style.format(self.console_mode_hotkey, "Переключиться на консольный режим"))
        print()

    def print_commands(self, commands: List[Command]):
        """Выводим список команд в консольном режиме"""
        table_style = "{0:<8} \t{1:<40}"
        print(table_style.format("Команда", "Описание"))
        for command in commands:
            print(table_style.format(f"{command.name}", f"{command.description}"))
        print(table_style.format("exit", "Вернуться в режим горячих клавиш"))
        print("\n ")

    def is_screen_locked(self) -> bool:
        """Определяем, что экран заблокирован по названию соответсвующего процесса"""
        process_name = "LogonUI.exe"
        outputall = subprocess.check_output("TASKLIST")
        return process_name in str(outputall)

    def restart_after_lock(self):
        """При блокировке экрана скрипты перестают работать, но они автоматически перезапускаются"""
        while not self.is_screen_locked():
            time.sleep(15)
        while True:
            time.sleep(2)
            if not self.is_screen_locked():
                print("Перезапуск после блокировки...\n")
                rerun_as_admin(True)
