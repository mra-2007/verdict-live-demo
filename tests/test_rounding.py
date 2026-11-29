from calc import total


def test_half_cent_rounds_up():
    assert total([1.006]) == 1.01
