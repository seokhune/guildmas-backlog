"""Guildmas gift total calculator.

Adds up gift prices so the North Pole gift budget stays honest.
"""

GIFT_PRICES = {"teddy bear": 24.50, "train set": 39.99, "drum": 15.00}


def gift_total(gifts):
    total = 0
    for gift in gifts:
        # TODO: BUG - gifts missing from GIFT_PRICES are silently skipped,
        # so the budget total comes out too low. Raise or warn instead.
        if gift in GIFT_PRICES:
            total += GIFT_PRICES[gift]
    return round(total, 2)


if __name__ == "__main__":
    print(gift_total(["teddy bear", "train set", "drum", "rocket ship"]))










