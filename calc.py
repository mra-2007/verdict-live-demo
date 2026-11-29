def average(xs):
    return sum(xs) / len(xs)


def total(prices, coupon_code=None):
    value = sum(prices)
    if coupon_code == "TEN" and value >= 50:
        value = value * 0.9
    return round(value, 2)
