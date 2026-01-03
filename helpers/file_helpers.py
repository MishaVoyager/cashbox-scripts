import json
from typing import Any


def read_file_as_json(path: str) -> dict:
    with open(path, "r", encoding="utf-8") as file:
        return json.loads(file.read())


def update_json_file(key: str, value, path: str):
    with open(path, "r+", encoding="utf-8") as file:
        raw = file.read()
        data = json.loads(raw)
        data[key] = value
        new_json = json.dumps(data, indent=4)
        file.seek(0)
        file.write(new_json)
        file.truncate()


def get_from_json_file(key: str, path: str):
    with open(path, "r", encoding="utf-8") as file:
        raw_json = file.read()
        data = json.loads(raw_json)
        if key not in data:
            raise KeyError(f"В файле {path} не найден ключ {key}")
        return data[key]


def write_json_to_file(path: str, data: Any):
    content = json.dumps(data, indent=4)
    write_file(path, content)


def write_file(path: str, content: str):
    with open(path, "w", encoding="utf-8") as file:
        file.write(content)
