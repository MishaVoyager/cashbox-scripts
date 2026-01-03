import random
import string


def gen_random_string(length: int) -> str:
    return "".join(random.choice(string.ascii_lowercase) for _ in range(length))


def get_random_numbers(length: int) -> str:
    return "".join(random.choice(string.digits) for _ in range(length))
