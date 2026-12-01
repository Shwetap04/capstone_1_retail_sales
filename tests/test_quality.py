import pandas as pd
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"

orders = pd.read_csv(DATA / "retail_orders.csv")
products = pd.read_csv(DATA / "products.csv")
customers = pd.read_csv(DATA / "customers.csv")


def test_source_files_loaded():
    """Verify source files contain data."""
    assert len(customers) > 0
    assert len(products) > 0
    assert len(orders) > 0


def test_unique_order_id():
    """Verify no duplicate order IDs exist."""
    assert orders["order_id"].is_unique


def test_positive_quantity():
    """Verify all order quantities are positive."""
    assert (orders["quantity"] > 0).all()


def test_non_negative_net_amount():
    """Verify net amount is never negative."""
    assert (orders["net_amount"] >= 0).all()


def test_non_negative_unit_price():
    """Verify product prices are non-negative."""
    assert (products["unit_price"] >= 0).all()


def test_customer_referential_integrity():
    """Verify all customer IDs in orders exist in customers."""
    assert set(orders["customer_id"]).issubset(
        set(customers["customer_id"])
    )


def test_product_referential_integrity():
    """Verify all product IDs in orders exist in products."""
    assert set(orders["product_id"]).issubset(
        set(products["product_id"])
    )


def test_row_count_requirement():
    """Verify each source file contains at least 500 rows."""
    assert len(customers) >= 500
    assert len(products) >= 500
    assert len(orders) >= 500