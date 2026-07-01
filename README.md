# Agentic AI Assignment

## Project Overview
This project implements a simple AI-style store assistant that can answer customer questions about orders and products. The agent decides which built-in tool to call and can combine tools for more complex questions such as finding a cheaper alternative for an ordered item.

## Architecture
- `tools.py` contains the three tools: `get_order`, `search_products`, and `get_product`.
- `agent.py` contains the agent logic, intent detection, and tool chaining.
- `app.py` provides a minimal Streamlit web interface.
- `data/` stores the sample order and product data.

## Folder Structure
```text
agentic_ai/
  app.py
  agent.py
  tools.py
  data/
    orders.json
    products.json
  README.md
  requirements.txt
```

## Tool Descriptions
- `get_order(order_id)`: Returns order details for a specific order ID or `None` if it does not exist.
- `search_products(query)`: Searches products by name, category, or description.
- `get_product(product_id)`: Returns product details for a specific product ID or `None` if it does not exist.

## How the AI Agent Works
The agent reads the user's question, detects intent, chooses the relevant tool or sequence of tools, and returns a clear customer-friendly response. It never exposes raw JSON or internal implementation details.

## How Tool Chaining Works
For questions such as finding a cheaper alternative for an item in an order, the agent first fetches the order, extracts the product ID, loads the product, and then searches for similar products in the same category with a lower price.

## Installation
```bash
pip install -r requirements.txt
```

## Run Instructions
### Streamlit UI
```bash
streamlit run app.py
```

Open the local URL shown in the terminal after running the command.

## Example Questions
- Where is my order ORD-1002?
- Show my order status.
- Tell me about product P101.
- Find wireless headphones.
- Search laptop under electronics.
- Is there a cheaper alternative to the shoes I ordered?
- Recommend similar products.
