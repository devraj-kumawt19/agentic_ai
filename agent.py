from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Optional

from tools import get_order, get_product, search_products

DATA_FILE = Path(__file__).resolve().parent / "data" / "orders.json"


def _extract_order_id(question: str) -> Optional[str]:
    match = re.search(r"\b(ORD-\d+)\b", question, re.IGNORECASE)
    return match.group(1).upper() if match else None


def _extract_product_id(question: str) -> Optional[str]:
    match = re.search(r"\b(P\d+)\b", question, re.IGNORECASE)
    return match.group(1).upper() if match else None


def _extract_search_query(question: str) -> str:
    cleaned = re.sub(
        r"\b(find|search|look for|show me|recommend|similar|products?|cheaper|alternative|under|for|about|the|a|an)\b",
        "",
        question,
        flags=re.IGNORECASE,
    )
    cleaned = cleaned.replace("my", "").strip(" ,.-")
    return cleaned


def _format_product_list(products: list[dict[str, object]]) -> str:
    if not products:
        return ""
    if len(products) == 1:
        item = products[0]
        return f"{item['name']} (₹{item['price']})"
    return ", ".join(f"{item['name']} (₹{item['price']})" for item in products[:3])


def _get_latest_order() -> Optional[dict[str, object]]:
    with DATA_FILE.open("r", encoding="utf-8") as handle:
        orders = json.load(handle)
    return orders[-1] if orders else None


def run_agent(question: str) -> str:
    if not question or not question.strip():
        return "I can help with orders and products. Please ask a question about your order or a product."

    normalized_question = question.strip()
    lowered_question = normalized_question.lower()

    order_id = _extract_order_id(normalized_question)
    product_id = _extract_product_id(normalized_question)

    if any(word in lowered_question for word in ["order", "status", "where", "track"]) and (
        order_id or "status" in lowered_question or "where" in lowered_question
    ):
        order = get_order(order_id) if order_id else _get_latest_order()
        if order is None:
            return f"I could not find an order with ID {order_id}. Please check the ID and try again." if order_id else "I could not find an order to check right now."

        status = str(order.get("status", "Unknown")).lower()
        product_id = str(order.get("product_id", "")).upper()
        product = get_product(product_id)
        product_description = product["name"] if product else product_id or "your item"

        return (
            f"Order {order.get('order_id', 'latest')} is currently {status}. "
            f"It contains {order.get('quantity', 0)} unit(s) of {product_description}."
        )

    if product_id or "tell me about product" in lowered_question or "tell me about" in lowered_question:
        resolved_product_id = product_id or _extract_product_id(normalized_question.replace("tell me about", ""))
        if not resolved_product_id:
            return "I can share product details. Please provide a product ID such as P101."

        product = get_product(resolved_product_id)
        if product is None:
            return f"I could not find a product with ID {resolved_product_id}. Please verify the product ID."

        return (
            f"{product['name']} is a {product['category'].lower()} item priced at ₹{product['price']}. "
            f"{product['description']}"
        )

    if any(word in lowered_question for word in ["find", "search", "look for", "show me"]):
        query = _extract_search_query(normalized_question)
        products = search_products(query)
        if not products:
            return "I could not find any matching products for that search. Please try a different keyword."

        details = _format_product_list(products)
        return f"I found the following products: {details}."

    if any(word in lowered_question for word in ["cheaper", "alternative", "similar", "recommend"]):
        if order_id:
            order = get_order(order_id)
            if order is None:
                return f"I could not find an order with ID {order_id}."

            current_product = get_product(order.get("product_id", ""))
            if current_product is None:
                return "The order references a product that is no longer available."

            category_matches = [
                item for item in search_products(current_product["category"])
                if item["product_id"] != current_product["product_id"] and item["price"] < current_product["price"]
            ]
            if not category_matches:
                return "I could not find a cheaper alternative in the same category right now."

            best_match = min(category_matches, key=lambda item: item["price"])
            return (
                f"A cheaper alternative is {best_match['name']} at ₹{best_match['price']}. "
                f"It is in the {best_match['category']} category and fits the same style."
            )

        fallback_query = _extract_search_query(normalized_question)
        if "shoe" in fallback_query.lower() or "shoes" in fallback_query.lower():
            shoe_products = search_products("shoes")
            if shoe_products:
                current_product = shoe_products[0]
                category_matches = [
                    item for item in search_products(current_product["category"])
                    if item["product_id"] != current_product["product_id"] and item["price"] < current_product["price"]
                ]
                if category_matches:
                    best_match = min(category_matches, key=lambda item: item["price"])
                    return (
                        f"A cheaper alternative is {best_match['name']} at ₹{best_match['price']}. "
                        f"It is in the {best_match['category']} category."
                    )

        products = search_products(fallback_query or "")
        if not products:
            return "I could not find suitable recommendations at the moment."

        details = _format_product_list(products)
        return f"Here are some recommendations: {details}."

    if "order" in lowered_question:
        return "I can help with your order. Please share the order ID if you want a specific update."

    if "product" in lowered_question:
        return "I can help with product details. Please share the product ID, for example P101."

    return "I can help answer questions about orders and products. Try asking about order status, product details, or product recommendations."
