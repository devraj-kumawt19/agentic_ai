from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Optional

DATA_DIR = Path(__file__).resolve().parent / "data"
ORDERS_FILE = DATA_DIR / "orders.json"
PRODUCTS_FILE = DATA_DIR / "products.json"


def _load_orders() -> list[dict[str, Any]]:
    with ORDERS_FILE.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def _load_products() -> list[dict[str, Any]]:
    with PRODUCTS_FILE.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def get_order(order_id: str) -> Optional[dict[str, Any]]:
    for order in _load_orders():
        if str(order.get("order_id", "")).upper() == str(order_id).upper():
            return order
    return None


def search_products(query: str) -> list[dict[str, Any]]:
    if not query or not query.strip():
        return _load_products()

    search_terms = [term.lower() for term in query.split() if term]
    matching_products: list[dict[str, Any]] = []

    for product in _load_products():
        haystack = " ".join(
            [
                str(product.get("name", "")),
                str(product.get("category", "")),
                str(product.get("description", "")),
            ]
        ).lower()
        if all(term in haystack for term in search_terms):
            matching_products.append(product)

    return matching_products


def get_product(product_id: str) -> Optional[dict[str, Any]]:
    for product in _load_products():
        if str(product.get("product_id", "")).upper() == str(product_id).upper():
            return product
    return None
