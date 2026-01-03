from helpers.random_helpers import get_random_numbers

"""Генерирует валидные ИНН для юрлиц и физлиц (ИП)"""

_control_nums_ul = (2, 4, 10, 3, 5, 9, 4, 6, 8)
_control_nums_fl = (
    (7, 2, 4, 10, 3, 5, 9, 4, 6, 8),
    (3, 7, 2, 4, 10, 3, 5, 9, 4, 6, 8),
)


def get_random_inn_ul() -> str:
    """Получить случайный ИНН Юридического Лица"""
    inn = get_random_numbers(9)
    return inn + _get_controls_inn_ul(inn)


def get_random_inn_fl() -> str:
    """Получить случайный ИНН Физического Лица"""
    inn = get_random_numbers(10)
    return inn + _get_controls_inn_fl(inn)


def _get_controls_inn_ul(inn: str) -> str:
    """Получить контрольное число для ИНН Юридического лица"""
    inn = inn[:-1] if len(inn) == 10 else inn
    inn += _get_control_number(_control_nums_ul, inn)
    return inn[-1]


def _get_controls_inn_fl(inn: str) -> str:
    """Получить контрольные числа для ИНН Физического лица"""
    inn = inn[:-2] if len(inn) == 12 else inn
    inn += _get_control_number(_control_nums_fl[0], inn)
    inn += _get_control_number(_control_nums_fl[1], inn)
    return inn[-2:]


def _get_control_number(control_nums, inn: str) -> str:
    num = str(sum([x * int(y) for (x, y) in zip(control_nums, inn)]) % 11)
    return num if num != "10" else "0"
