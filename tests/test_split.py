from calc import split_bill


def test_split_evenly():
    assert split_bill([30], 3) == [10.0, 10.0, 10.0]


def test_split_with_coupon():
    assert split_bill([100], 2, coupon_code="TEN") == [45.0, 45.0]
