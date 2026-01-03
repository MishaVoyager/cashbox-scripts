import pytest

from helpers.console_helpers import input_number, input_number_array, ask_option_number_from_one, try_ask_option_number


def test_try_ask_option_number_ok(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr("builtins.input", lambda _: "1")
    assert try_ask_option_number(["Option 1"]) == 1


def test_try_ask_option_number_value_error(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr("builtins.input", lambda _: "3")
    assert try_ask_option_number(["Option 1", "Option 2"]) == -1


def test_try_ask_option_number_type_error(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr("builtins.input", lambda _: "f")
    assert try_ask_option_number(["Option 1", "Option 2"]) == -1


def test_ask_option_number_from_one_ok(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr("builtins.input", lambda _: "1")
    assert ask_option_number_from_one(["Option 1"]) == 1


def test_ask_option_number_from_one_value_error(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr("builtins.input", lambda _: "3")
    with pytest.raises(ValueError):
        ask_option_number_from_one(["Option 1", "Option 2"])


def test_ask_option_number_from_one_type_error(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr("builtins.input", lambda _: "f")
    with pytest.raises(TypeError):
        ask_option_number_from_one(["Option 1", "Option 2"])


def test_input_number_error(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr("builtins.input", lambda _: "f")
    with pytest.raises(TypeError):
        input_number()


def test_input_number_success(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr("builtins.input", lambda _: "4")
    assert input_number() == 4


def test_input_numbers_error(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr("builtins.input", lambda _: "4 f")
    with pytest.raises(TypeError):
        input_number_array()


def test_input_numbers_success(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr("builtins.input", lambda _: "1 2 3")
    assert input_number_array() == [1, 2, 3]
