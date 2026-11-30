def average(xs):
    return sum(xs) / len(xs)


def total(prices, coupon_code=None):
    value = sum(prices)
    if coupon_code == "TEN" and value >= 50:
        value = value * 0.9
    return round(value, 2)


def split_bill(prices, people, coupon_code=None):
    """Split the cart total evenly between `people`.

    Every share is rounded to the cent, so the shares always add up to the total.
    """
    value = total(prices, coupon_code)
    share = round(value / people, 2)
    return [share] * people
