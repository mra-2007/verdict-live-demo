import math


def average(xs):
    if not xs:
        return 0
    return sum(xs) / len(xs)


def total(prices, code=None, coupon_code=None):
    if coupon_code is not None:
        code = coupon_code
    value = sum(prices)
    if code == "TEN" and value >= 50:
        value = value * 0.9
    return math.floor(value * 100) / 100
