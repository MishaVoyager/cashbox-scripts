import pytest

from helpers.inn_generator import _get_controls_inn_ul, _get_controls_inn_fl


@pytest.mark.parametrize("real_inn", ["245801671843", "810700624122", "421710073190"])
def test_inn_for_fl(real_inn):
    actual_control_numbers = _get_controls_inn_fl(real_inn[:-2])
    assert actual_control_numbers == real_inn[-2:]


@pytest.mark.parametrize("real_inn", ["7842024502", "7842439200", "9405001425"])
def test_inn_for_ul(real_inn):
    actual_control_numbers = _get_controls_inn_ul(real_inn[:-1])
    assert actual_control_numbers == real_inn[-1]
