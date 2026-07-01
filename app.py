from __future__ import annotations

import streamlit as st

from agent import run_agent


def main() -> None:
    st.set_page_config(page_title="Agentic AI Store Assistant", layout="centered")
    st.title("Agentic AI Store Assistant")
    st.write("Ask about orders, products, or request recommendations.")

    question = st.text_input("Customer question", value="", max_chars=150)
    if st.button("Ask") and question.strip():
        response = run_agent(question)
        st.markdown("**Response:**")
        st.success(response)

    if st.button("Example questions"):
        st.write(
            "- Where is my order ORD-1002?\n"
            "- Show my order status.\n"
            "- Tell me about product P101.\n"
            "- Find wireless headphones.\n"
            "- Search laptop under electronics.\n"
            "- Is there a cheaper alternative to the shoes I ordered?"
        )


if __name__ == "__main__":
    main()
