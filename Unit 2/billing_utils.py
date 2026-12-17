# Name: Rudransh Kumar
# Roll Number: RU-25-11221
# Unit: 2
# Question Number: 2.1 - Custom Helper Module (billing_utils.py)
import math


def calculate_discount(subtotal):
    if subtotal >= 5000:
        return round(subtotal * 0.15, 2)
    elif subtotal >= 2000:
        return round(subtotal * 0.10, 2)
    elif subtotal >= 1000:
        return round(subtotal * 0.05, 2)
    return 0.0


def calculate_gst(amount, rate=0.18):
    return round(amount * rate, 2)


def round_grand_total(amount):
    return math.ceil(amount)