from typing import List

import keyboard


def first_symbol_lower(text: str):
    return text[0].lower() + text[1:]


def clean_console_input():
    for _ in range(100):
        keyboard.press_and_release("backspace")


def print_error(message: str = "При выполнении скрипта возникла ошибка, попробуйте снова"):
    """Печатает текст ошибки на красном фоне"""
    print(f'\n{message}\n\n')


def print_success(message: str = "Скрипт завершился успешно!"):
    """Печатает текст успеха на зеленом фоне"""
    print(f'\n{message}\n\n')


def input_number_array(message: str = "") -> list[int]:
    if message != "":
        message = f"\n{message}\n\n"
    numbers = input(message).strip().split()
    for number in numbers:
        if not number.isdigit():
            raise TypeError("Вы ввели не число")
    return list(map(int, numbers))


def try_ask_option_number(options: List[str], message: str = "Введите номер варианта") -> int:
    try:
        return ask_option_number_from_one(options, message)
    except (TypeError, ValueError) as e:
        print(f"\r\n{e.args[0]}\r\n")
        return -1


def ask_option_number_from_one(options: List[str], message: str = "Введите номер варианта"):
    """Запросить у пользователя номер нужной опции"""
    print(get_options_message(options, message))
    option_number = input_number()
    if option_number > len(options) or option_number < 1:
        raise ValueError("Выбран некорректный вариант")
    return option_number


def ask_option_numbers_from_one(options: List, message: str = "Введите номер варианта"):
    """Запросить у пользователя номера нужных опций"""
    print(get_options_message(options, message))
    option_numbers = input_number_array()
    for number in option_numbers:
        if number > len(options) or number < 1:
            raise ValueError("Выбран некорректный вариант")
    return option_numbers


def input_number(message: str = "") -> int:
    if message != "":
        message = f"\n{message}\n\n"
    number = input(message).strip()
    if not number.isdigit():
        raise TypeError("Вы ввели не число")
    return int(number)


def get_options_message(options: List[str], message: str = "Введите номер варианта") -> str:
    """Пронумеровать и вывести в консоль список опций"""
    result = ""
    if message != "":
        result += f"\r\n\r\n{message}\r\n\r\n"
    for index, name in enumerate(options):
        result += f"{str(index + 1)}. {name}\r\n"
    result += "\r\n"
    return result
