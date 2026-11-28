from calc import average, total


def test_average_basic():
    assert average([2, 4]) == 3


def test_total_plain():
    assert total([10, 20]) == 30


def test_total_coupon():
    assert total([60], coupon_code="TEN") == 54.0
