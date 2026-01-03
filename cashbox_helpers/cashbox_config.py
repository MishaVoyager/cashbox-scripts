from typing import Optional

from helpers.file_helpers import read_file_as_json, write_json_to_file

STAGES = [
    "https://market.testkontur.ru",
    "https://market-dev.testkontur.ru",
    "https://market-staging-3.testkontur.ru",
    "https://market-testing-1.testkontur.ru",
    "https://market-testing-2.testkontur.ru",
    "https://market-testing-3.testkontur.ru",
    "https://market.kontur.ru"
]


def change_kkm_port_in_config(config_path: str, fake_kkm_port: Optional[int]) -> None:
    config = read_file_as_json(config_path)
    config["settings"][0]["fakeKkmPort"] = fake_kkm_port
    write_json_to_file(config_path, config)


def change_stage_in_config(config_path: str, stage_address: str) -> None:
    data = read_file_as_json(config_path)
    data["settings"][0]["cashboxBackendUrl"] = stage_address
    data["settings"][0]["publicMarketUrl"] = stage_address
    data["settings"][0]["loyaltyCashboxClientUrl"] = stage_address + "/loyaltyCashboxApi"
    write_json_to_file(config_path, data)
