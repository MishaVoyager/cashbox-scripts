#!/usr/bin/env python3

"""Генирирует коды маркировки и вставляет их в режиме сканера"""

import re
import sys
import time
from enum import Enum
from typing import List, Optional

from keyboard import KeyboardEvent

from helpers.console_helpers import input_number, try_ask_option_number, ask_option_number_from_one
from helpers.python_helpers import install_libs, install_pip
from helpers.random_helpers import gen_random_string, get_random_numbers
from helpers.win_helpers import rerun_as_admin

try:
    import keyboard
    import pyperclip
except ImportError:
    install_pip()
    install_libs(["keyboard", "pyperclip"])
    input("\nУстановились недостающие библиотеки. Пожалуйста, перезапустите приложение\n")
    sys.exit()

SECONDS_BETWEEN_KEY_PRESSES = 0.02
SECONDS_AFTER_SWITCHING_WINDOW = 0.5
SECONDS_TO_MANUALLY_SWITCH_WINDOW = 5
NEED_GS_BEFORE = ["91", "92", "93", "3103", "8005"]
ALPHABET_FOR_PRICE_ENCODE = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!\"%&'*+-./_,:;=<>?"
LAST_MARK = ""
BARCODE = "4422754347181"


class ScanMode(str, Enum):
    """Режим выбора кода маркировки"""

    GENERATOR = "Сгенерировать код маркировки"
    CLIPBOARD = "Вставить текст из буфера"
    LAST = "Прошлый код маркировки"
    CHANGE_BARCODE = "Заменить ШК, с которым генерятся КМ"

    @classmethod
    def get_values(cls):
        return [i.value for i in cls]

    @classmethod
    def get_name_from_value(cls, value):
        return next((member for member in cls if member.value == value), None)

    @classmethod
    def get_name_from_option_number(cls, option_number: int):
        value = cls.get_values()[option_number - 1]
        return cls.get_name_from_value(value)


class MarkType(str, Enum):
    """Типы маркировки"""

    BARCODE = "Штрихкод (EAN-13)"
    SHORT_13 = "Вода, безалко напитки, бады, бакалея, авто жидкость, расто масла (короткий формат с 93, длина серийника 13 символов)"
    LONG_13 = "Те же (кроме воды и безалко напитков) + медизделия, лекарства, велосипеды, ветпрепараты, шины, духи и туалетка, одежда (длинный формат с 91 и 92, длина серийника 13 символов)"
    SHORT_6 = "Морепродукты, корма для животных, косметика и бытовая химия, консервы (короткий формат с 93, длина серийника 6 символов)"
    LONG_6 = "Те же, что и пунктом выше, но с длинным форматом (с 91 и 92, длина серийника 6 символов)"
    PHOTO = "Фотоаппаратура длинный формат (с 91 и 92, длина серийника 20 символов)"
    SHOES = "Обувь длинный формат (с 91 и 92, значение кода проверки 88 символов)"
    HARD_ALCO = "Алкоголь (150 рандомных символов)"
    TOBACCO = "Сигареты (с МРЦ)"
    MILK = "Молоко"
    FURS = "Шубы (Code-128)"
    BEER = "Пиво (алко и безалко)"

    @classmethod
    def get_values(cls):
        return [i.value for i in cls]


def get_mark_for(mode: ScanMode):
    global LAST_MARK
    global BARCODE
    if mode == ScanMode.GENERATOR:
        mark_number = ask_option_number_from_one(MarkType.get_values())
        mark_type = list(MarkType)[mark_number - 1]
        mark = gen_mark(mark_type, BARCODE)
    elif mode == ScanMode.LAST:
        mark = LAST_MARK
    elif mode == ScanMode.CLIPBOARD:
        mark = pyperclip.paste()
    elif mode == ScanMode.CHANGE_BARCODE:
        number = str(input_number("Замените дефолтный ШК на свой (13 символов без ведущего нуля)"))
        if len(number) != 13:
            raise ValueError("ШК должен состоять из 13 символов")
        if calculate_barcode_control_number(number[:-1]) != number[-1]:
            raise ValueError("Невалидный ШК: последнее число не соответствует контрольному номеру")
        BARCODE = number
        mark_number = ask_option_number_from_one(MarkType.get_values())
        mark_type = list(MarkType)[mark_number - 1]
        mark = gen_mark(mark_type, BARCODE)
    else:
        raise ValueError("Недопустимое значение режима сканирования")
    LAST_MARK = mark
    return mark


def paste_mark_in_scanner_mode(mark: str) -> str:
    """Вставляем код маркировки с GS-символами в нужных местах"""
    splitted_mark = _split_mark_by_gs_symbols(mark)
    for index, part in enumerate(splitted_mark):
        if index != 0:
            paste_gs_from_keyboard()
        paste_from_keyboard(part)
    return ''.join(splitted_mark)


def paste_from_keyboard(text: str):
    """Строка вставляется посимвольно, имитируя нажатие клавиш"""
    for letter in text:
        keyboard.write(letter)
        time.sleep(SECONDS_BETWEEN_KEY_PRESSES)


def paste_gs_from_keyboard():
    """Скрипты имитируют GS-символ нажатием F8 - точно также, как сканеры"""
    keyboard.send("F8")
    time.sleep(SECONDS_BETWEEN_KEY_PRESSES)


def gen_mark(product_type: MarkType, barcode: str = "4422754347181") -> str:
    """Генерируем КМ по формату для определенной товарной группы"""
    if product_type == MarkType.SHORT_13:
        return f"010{barcode}21{gen_random_string(13)}93{gen_random_string(4)}"
    elif product_type == MarkType.LONG_13:
        return f"010{barcode}21{gen_random_string(13)}91{gen_random_string(4)}92{gen_random_string(44)}"
    elif product_type == MarkType.SHORT_6:
        return f"010{barcode}21{gen_random_string(6)}93{gen_random_string(4)}"
    elif product_type == MarkType.LONG_6:
        return f"010{barcode}21{gen_random_string(6)}91{gen_random_string(4)}92{gen_random_string(44)}"
    elif product_type == MarkType.PHOTO:
        return f"010{barcode}21{gen_random_string(20)}91{gen_random_string(4)}92{gen_random_string(44)}"
    elif product_type == MarkType.SHOES:
        return f"010{barcode}21{gen_random_string(13)}91{gen_random_string(4)}92{gen_random_string(88)}"
    elif product_type == MarkType.TOBACCO:
        price = int(input("\nКакой нужен МРЦ в копейках?\n").strip())
        encoded_price = _encode_price_for_mark(price)
        return f"0{barcode}{gen_random_string(7)}{encoded_price}{gen_random_string(4)}"
    elif product_type == MarkType.MILK:
        weight = input("\nКакой вес нужен в граммах?\n").strip()
        weight_group = "0" * (6 - len(weight)) + weight
        mark = f"010{barcode}21{gen_random_string(6)}93{gen_random_string(4)}"
        if weight_group != "000000":
            mark += f"3103{weight_group}"
        return mark
    elif product_type == MarkType.FURS:
        return f"RU-{get_random_numbers(6)}-{gen_random_string(3).upper()}{get_random_numbers(7)}"
    elif product_type == MarkType.BEER:
        # хак, чтобы избежать лишних GS перед случайно сгенерированными 91, 92, 93
        serial_number = get_random_numbers(7).replace("9", "1")
        return f"010{barcode}21{serial_number}93{gen_random_string(4)}"
    elif product_type == MarkType.HARD_ALCO:
        return gen_random_string(150)
    elif product_type == MarkType.BARCODE:
        return gen_barcode()
    else:
        raise ValueError("Неправильный тип маркировки!")


def gen_barcode(raw_barcode: Optional[str] = None):
    """Генерируем валидный штрихкод"""
    if raw_barcode is None:
        raw_barcode = "3" + get_random_numbers(11)
    control_number = calculate_barcode_control_number(raw_barcode)
    return raw_barcode + control_number


def calculate_barcode_control_number(raw_barcode: str) -> str:
    rates = "131313131313"
    sum_result = 0
    for i in range(len(raw_barcode)):
        sum_result += int(raw_barcode[i]) * int(rates[i])
    control_number = 10 - sum_result % 10
    return str(control_number)


def _split_mark_by_gs_symbols(mark: str) -> List[str]:
    """Превращает КМ в массив строк, между которыми сканер должен вставлять GS-символ"""
    mark = _clean_current_gs_symbols(mark)
    indexes = [0] + _get_gs_positions(mark, 20, 40) + [len(mark)]
    return list(map(lambda x: mark[x[0]:x[1]], zip(indexes, indexes[1:])))


def _encode_price_for_mark(price: int) -> str:
    """Кодируем произвольный МРЦ для группы из 4 символов в код маркировки"""
    res = [" "] * 4
    positions = [0] * 4
    for index in range(len(positions) - 1, -1, -1):
        if price != 0:
            positions[index] = price % 80
            price = price // 80
        res[index] = ALPHABET_FOR_PRICE_ENCODE[positions[index]]
    return "".join(res)


def _clean_current_gs_symbols(mark: str) -> str:
    return "".join(re.split(r"\\u001d||\r\n", mark))


def _get_gs_positions(mark: str, from_position: int, to_position: int) -> List[int]:
    gs_positions = [mark.rfind(group, from_position, to_position) for group in NEED_GS_BEFORE]
    return sorted([pos for pos in gs_positions if pos != -1])


def _try_paste_mark(mark: str) -> None:
    """Пытается переключиться alt + tab и вставить код маркировки посимвольно"""
    try:
        keyboard.press_and_release("alt+tab")
        time.sleep(SECONDS_AFTER_SWITCHING_WINDOW)
    except IndexError:
        # на маке не работает alt+tab, приходится переключаться на нужное окно вручную
        print(
            f"\r\nПереключитесь на нужное окно. Код маркировки вставится посимвольно через {SECONDS_TO_MANUALLY_SWITCH_WINDOW} секунд\r\n")
        time.sleep(SECONDS_TO_MANUALLY_SWITCH_WINDOW)
    try:
        mark = paste_mark_in_scanner_mode(mark)
        pyperclip.copy(mark)
        print(f"\r\nВы вставили код маркировки, и он в вашем буфере:\r\n{mark}")
    except StopIteration:
        # на линуксе не работает вставка прописных букв и !"%?*_:?
        print("\r\nНе удалось отсканировать один из символов\r\n")


def record_keyboard_events(until_key_pressed="Esc") -> List[KeyboardEvent]:
    """Записывает события до нажатия определенной клавиши. Игнорирует нажатие Энтера"""
    keyboard.start_recording()
    keyboard.block_key(28)
    keyboard.wait(until_key_pressed)
    keyboard.unblock_key(28)
    return keyboard.stop_recording()


def get_mark_code_from_events(events: List[KeyboardEvent]) -> List[str]:
    """Интерпретирует введенные символы (в обычном режиме или с альтпоследовательностями)"""
    result = []
    alt_mode = False
    alt_sequence = ""
    stack = []
    for event in events:
        if len(stack) == 0:
            if event.name == "alt" and event.event_type == "down":
                alt_mode = True
            elif event.name == "alt" and event.event_type == "up":
                alt_mode = False
                if alt_sequence != "":
                    result.append(chr(int(alt_sequence)))
                    alt_sequence = ""
            elif event.event_type == "down":
                stack.append(event)
        else:
            pressed = stack.pop()
            if event.event_type == "up" and event.name == pressed.name:
                if alt_mode:
                    if event.name.isdigit():
                        alt_sequence += event.name
                else:
                    result.append(event.name)
    return result


def main():
    print("""Сканер кодов маркировки к вашим услугам! 
Если столкнулись со сложностями или есть идеи, пишите сюда:
https://staff.skbkontur.ru/survey/6782189db75db35e252a1346\n""")

    while True:
        source_values = [
            ScanMode.GENERATOR.value,
            ScanMode.CLIPBOARD.value,
            ScanMode.LAST.value,
            ScanMode.CHANGE_BARCODE.value,
            "Протестить ввод (до нажатия ESC)",
            "Выйти"
        ]
        source_option = try_ask_option_number(source_values, "Что сделать?")
        if source_option == -1:
            continue
        elif source_option == len(source_values):
            print("\r\nВы закончили работать со сканером\r\n")
            sys.exit()
        elif source_option == len(source_values) - 1:
            events = record_keyboard_events()
            filtered_events = [i for i in events if i.name not in ["enter", "esc", "tab", "backspace"]]
            formatted_events = [f"{i.name} {'down' if i.event_type == 'down' else 'up'}\r\n" for i in filtered_events]
            mark_code = get_mark_code_from_events(filtered_events)
            formatted_mark_code = list(map(lambda x: x if x not in ("f8", "f12", "") else r'\u001d', mark_code))
            print(f"\r\n\r\nВаш ввод посимвольно:\r\n{''.join(formatted_events)}\r\n")
            print(f"Строка целиком:\r\n{''.join(formatted_mark_code)}")
        else:
            scan_mode = list(ScanMode)[source_option - 1]
            mark = try_get_mark_for(scan_mode)
            if mark:
                _try_paste_mark(mark)


def try_get_mark_for(scan_mode: ScanMode) -> Optional[str]:
    try:
        return get_mark_for(scan_mode)
    except (TypeError, ValueError) as e:
        print(f"\r\n{e.args[0]}\r\n")


if __name__ == "__main__":
    rerun_as_admin()
    main()
