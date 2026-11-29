import pandas as pd

def validate_orders(orders):
    assert (orders["quantity"] > 0).all()
    assert (orders["unit_price"] >= 0).all()

    orders["gross_amount_calc"] = (
        orders["quantity"] *
        orders["unit_price"]
    )

    orders["net_amount_calc"] = (
        orders["gross_amount_calc"]
        * (1 - orders["discount_pct"])
    )

    return orders