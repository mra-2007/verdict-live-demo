def average(xs):
    return sum(xs) / len(xs)


def total(prices, coupon_code=None):
    value = sum(prices)
    if coupon_code == "TEN" and value >= 50:
        value = value * 0.9
    return round(value, 2)

def bulk_discount(quantity, price):
    """10% off from 10 items upward."""
    if quantity > 10:
        return round(quantity * price * 0.9, 2)
    return round(quantity * price, 2)
