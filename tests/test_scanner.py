import pytest
from keyboard import KeyboardEvent

from scanner import _encode_price_for_mark, gen_barcode, MarkType, gen_mark, _split_mark_by_gs_symbols, \
    get_mark_code_from_events


@pytest.mark.parametrize("price, expected", [(0, "AAAA"), (1, "AAAB"), (1000000, "B=UA")])
def test_encode_price_for_mark(price, expected):
    coded_min_price = _encode_price_for_mark(price)
    assert coded_min_price == expected


@pytest.mark.parametrize("real_barcode", ["3321339135834", "2100000000418"])
def test_gen_barcode(real_barcode):
    actual_control_number = gen_barcode(real_barcode[:-1])[-1]
    assert actual_control_number == real_barcode[-1]


@pytest.mark.parametrize("weight, expected", [("985931", "985931"), ("1", "000001")])
def test_gen_mark_milk(monkeypatch: pytest.MonkeyPatch, weight, expected):
    monkeypatch.setattr("builtins.input", lambda _: weight)
    mark = gen_mark(MarkType.MILK)
    assert "3103" in mark
    assert mark[-6:] == expected


def test_gen_mark_milk_without_weight(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr("builtins.input", lambda _: "0")
    mark = gen_mark(MarkType.MILK)
    assert "3103" not in mark
    assert mark[-6:] != "000000"


@pytest.mark.parametrize(
    "mark, splitted_mark",
    [
        (
                r"010210000000008121mmykmz\u001d93TrJ1\u001d3103005678",
                ["010210000000008121mmykmz", "93TrJ1", "3103005678"]
        ),
        (
                r"010210000000008121mmykmz93TrJ13103005678",
                ["010210000000008121mmykmz", "93TrJ1", "3103005678"]
        ),
        (
                r"04606203086627-UWzSA8AABUptys",
                ["04606203086627-UWzSA8AABUptys"]
        ),
        (
                r"(01)03221424250793(21)Xz&NASDPoeBd&0000000(91)8039(92)f4+32XYI/05BpU41ug3v1J8+t/9oaAutrfUzgVBWsQ==",
                [
                    "(01)03221424250793(21)Xz&NASDPoeBd&0000000(91)8039(92)f4+32XYI/05BpU41ug3v1J8+t/9oaAutrfUzgVBWsQ=="
                ]
        ),
        (
                r"01030410947877712152TZW&93cAce31031234567",
                ["01030410947877712152TZW&", "93cAce", "31031234567"]
        ),
        (
                r"RU-430302-ABC0686893",
                ["RU-430302-ABC0686893"]
        ),
        (
                r"3595193310382",
                ["3595193310382"]
        ),
        (
                "010210000000\r\n008121mmykmz93TrJ13103005678",
                ["010210000000008121mmykmz", "93TrJ1", "3103005678"]
        ),
        (
                r"010462930887704421DzkcYt2\u001d8005177000\u001d93dGVz",
                ["010462930887704421DzkcYt2", "8005177000", "93dGVz"]
        ),
        (
                r"010462930887704421DzkcYt2\u001d8005177000\u001d93dGVz",
                ["010462930887704421DzkcYt2", "8005177000", "93dGVz"]
        ),
        (
                "010210000000046321123456789723491444492fqkflqkkfwjfkqwjflqwkfjwkjf",
                ["0102100000000463211234567897234", "914444", "92fqkflqkkfwjfkqwjflqwkfjwkjf"]
        )
    ])
def test_format_mark(mark, splitted_mark):
    assert _split_mark_by_gs_symbols(mark) == splitted_mark


@pytest.mark.parametrize(
    "rows, expected",
    [
        ([("q", "down"), ("q", "up"), ("i", "down"), ("i", "up")], ["q", "i"]),
        ([("alt", "down"), ("1", "down"), ("1", "up"), ("1", "down"), ("1", "up"), ("3", "down"), ("3", "up"),
          ("alt", "up")], ["q"]),
        ([("r", "down"), ("r", "up"), ("alt", "down"), ("0", "down"), ("0", "up"), ("2", "down"), ("2", "up"),
          ("9", "down"), ("9", "up"), ("alt", "up"), ("i", "down"), ("i", "up")], ["r", "", "i"]),
        ([("r", "down"), ("r", "down"), ("q", "up"), ("q", "down")], []),
        ([("r", "down"), ("r", "up"), ("alt", "down"), ("alt", "up"), ("s", "down"), ("s", "up")], ["r", "s"]),
        ([("alt", "down"), ("q", "down"), ("q", "up"), ("tab", "down"), ("tab", "up"), ("&", "down"), ("&", "up"),
          ("alt", "up")], []),
        ([("ctrl", "down"), ("q", "down"), ("q", "up"), ("ctrl", "up")], [])
    ],
    ids=["simple_mode", "alt_mode", "combo_mode", "ignore_mismatch", "ignore_empty_alt_sequence",
         "ignore_alt_sequence_without_numbers", "ignore_combo_without_alt"])
def test_get_str_from_key_presses(rows, expected):
    events = list(map(lambda x: KeyboardEvent(name=x[0], event_type=x[1], scan_code=""), rows))
    assert get_mark_code_from_events(events) == expected
