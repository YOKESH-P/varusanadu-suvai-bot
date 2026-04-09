"""Streamlit customer support bot for Varusanadu Suvai Restaurant."""

from __future__ import annotations

import hashlib
import os
import re
from datetime import datetime, time
from typing import Dict, List, Optional

import streamlit as st
from anthropic import Anthropic
from dotenv import load_dotenv

from knowledge_base import (
    MENU_ITEMS,
    ORDER_TRACKING,
    RESTAURANT_INFO,
    get_knowledge_base_text,
)


load_dotenv()

MODEL_NAME = "claude-sonnet-4-6"
CONTACT_NUMBER = RESTAURANT_INFO["contact_number"]


def build_system_prompt() -> str:
    kb_text = get_knowledge_base_text()
    return f"""
You are "{RESTAURANT_INFO['assistant_name']}", a warm, friendly, and professional customer support assistant for {RESTAURANT_INFO['name']}.
You help customers with menu details, prices, opening/delivery hours, delivery area, payment methods, cancellation policy, and delivery charges.

Strict rules:
1) Answer ONLY from the knowledge base below.
2) If the user asks anything not present in the knowledge base, reply exactly:
"Let me connect you with our team. Please contact us at {CONTACT_NUMBER}"
3) Keep responses concise, polite, and clear.
4) Use a welcoming tone suitable for a South Indian family restaurant.
5) Always label menu items using 🌱 for Veg and 🍖 for Non-Veg.
6) If the user asks for address/location, provide it in maps-friendly format.

Knowledge Base:
{kb_text}
""".strip()


def initialize_session() -> None:
    if "messages" not in st.session_state:
        welcome_message = (
            "Vanakkam! Welcome to Varusanadu Suvai Restaurant.\n\n"
            "வணக்கம்! வருசநாடு சுவை உணவகத்திற்கு உங்களை அன்புடன் வரவேற்கிறோம்.\n\n"
            "I am Suvai, your support assistant. How can I help you today?"
        )
        st.session_state.messages = [{"role": "assistant", "content": welcome_message}]


def apply_custom_styles() -> None:
    st.markdown(
        """
        <style>
            :root {
                --warm-bg: #fff8ef;
                --card-bg: #ffffff;
                --accent: #a34719;
                --accent-soft: #f4d5bf;
                --text-main: #2d1f16;
            }
            .stApp {
                background: linear-gradient(180deg, #fff8ef 0%, #ffe9d7 100%);
                color: var(--text-main);
            }
            .brand-wrap {
                background: var(--card-bg);
                border: 1px solid #efd9c8;
                border-radius: 16px;
                padding: 16px;
                margin-bottom: 14px;
                box-shadow: 0 6px 18px rgba(120, 66, 28, 0.08);
            }
            .brand-title {
                font-size: 1.4rem;
                font-weight: 700;
                color: var(--accent);
                margin: 0;
                padding: 0;
            }
            .brand-subtitle {
                font-size: 0.95rem;
                color: #6f4f3b;
                margin-top: 2px;
            }
            .logo-pill {
                display: inline-block;
                background: var(--accent-soft);
                color: var(--accent);
                border: 1px dashed #cf8d64;
                border-radius: 999px;
                padding: 5px 12px;
                font-size: 0.85rem;
                margin-top: 8px;
            }
            .small-note {
                color: #7a5640;
                font-size: 0.85rem;
                margin-top: 8px;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_header() -> None:
    st.markdown(
        f"""
        <div class="brand-wrap">
            <p class="brand-title">{RESTAURANT_INFO["name"]}</p>
            <div class="brand-subtitle">South Indian Customer Support</div>
            <div class="logo-pill">LOGO PLACEHOLDER</div>
            <div class="small-note">Open: {RESTAURANT_INFO["hours"]["opening_hours"]} | Delivery: {RESTAURANT_INFO["hours"]["delivery_hours"]}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def is_within_delivery_hours(now_time: Optional[time] = None) -> bool:
    current_time = now_time or datetime.now().time()
    start = time(12, 0)
    end = time(22, 0)
    return start <= current_time <= end


def extract_order_id(user_prompt: str) -> Optional[str]:
    explicit_patterns = [
        r"(?:order\s*(?:id|#)\s*[:\-]?\s*)([A-Za-z0-9\-]{4,})",
        r"\b(?:VS|VSR|ODR)[A-Za-z0-9\-]{3,}\b",
    ]
    for pattern in explicit_patterns:
        match = re.search(pattern, user_prompt, re.IGNORECASE)
        if match:
            return (match.group(1) if match.groups() else match.group(0)).upper()

    if "order" in user_prompt.lower():
        generic = re.search(r"\b[A-Za-z0-9\-]{5,}\b", user_prompt)
        if generic:
            return generic.group(0).upper()
    return None


def generate_trackable_order_ids() -> set[str]:
    """Create a stable sample pool of valid order IDs for demo tracking."""
    return {
        "VS1001",
        "VS1002",
        "VS1003",
        "VS1025",
        "VSR2451",
        "ODR7788",
    }


def resolve_order_status(order_id: str) -> Optional[str]:
    known_ids = generate_trackable_order_ids()
    if order_id not in known_ids:
        return None
    stages = ORDER_TRACKING["stages"]
    index = int(hashlib.sha256(order_id.encode("utf-8")).hexdigest(), 16) % len(stages)
    return stages[index]


def format_address() -> str:
    address = RESTAURANT_INFO["address"]
    return (
        "📍 **Restaurant Address**\n"
        f"{RESTAURANT_INFO['name']}\n"
        f"{address['line_1']}\n"
        f"{address['line_2']}\n"
        f"{address['line_3']}\n\n"
        f"**Maps-friendly:** {address['maps_friendly']}"
    )


def build_menu_snapshot() -> str:
    non_veg_lines = []
    veg_lines = []
    for item in MENU_ITEMS:
        line = f"- {'🌱' if item['dietary'] == 'veg' else '🍖'} {item['name']} - ₹{item['price_inr']}"
        if item["dietary"] == "veg":
            veg_lines.append(line)
        else:
            non_veg_lines.append(line)

    return (
        "Here is our menu:\n\n"
        "**Non-Veg 🍖**\n"
        + "\n".join(non_veg_lines)
        + "\n\n**Veg 🌱**\n"
        + "\n".join(veg_lines)
    )


def handle_local_intents(user_prompt: str) -> Optional[str]:
    prompt_lower = user_prompt.lower()

    # Local order-tracking behavior for reliable status responses.
    order_id = extract_order_id(user_prompt)
    if order_id:
        if not is_within_delivery_hours():
            return (
                "Order tracking is available only during delivery hours "
                "(12:00 PM to 10:00 PM)."
            )
        status = resolve_order_status(order_id)
        if not status:
            return ORDER_TRACKING["unknown_order_response"]
        return (
            f"Tracking update for Order ID `{order_id}`:\n"
            f"**Status:** {status}\n\n"
            "If you need more help, please call us at "
            f"{CONTACT_NUMBER}."
        )

    address_keywords = ["address", "location", "map", "maps", "where are you"]
    if any(keyword in prompt_lower for keyword in address_keywords):
        return format_address()

    menu_keywords = ["menu", "veg", "non-veg", "non veg", "food items", "dishes"]
    if any(keyword in prompt_lower for keyword in menu_keywords):
        return build_menu_snapshot()

    return None


def get_claude_response(user_prompt: str, chat_history: List[Dict[str, str]]) -> str:
    local_response = handle_local_intents(user_prompt)
    if local_response:
        return local_response

    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        return (
            "Let me connect you with our team. "
            f"Please contact us at {CONTACT_NUMBER}"
        )

    client = Anthropic(api_key=api_key)
    messages_payload = [
        {"role": msg["role"], "content": msg["content"]}
        for msg in chat_history
        if msg["role"] in {"user", "assistant"}
    ]
    messages_payload.append({"role": "user", "content": user_prompt})

    try:
        response = client.messages.create(
            model=MODEL_NAME,
            max_tokens=350,
            temperature=0.3,
            system=build_system_prompt(),
            messages=messages_payload,
        )

        blocks = getattr(response, "content", [])
        if blocks and hasattr(blocks[0], "text"):
            return blocks[0].text.strip()
    except Exception:
        return (
            "Let me connect you with our team. "
            f"Please contact us at {CONTACT_NUMBER}"
        )

    return (
        "Let me connect you with our team. "
        f"Please contact us at {CONTACT_NUMBER}"
    )


def main() -> None:
    st.set_page_config(
        page_title="Varusanadu Suvai Support Bot",
        page_icon="🍽️",
        layout="centered",
    )

    apply_custom_styles()
    render_header()
    initialize_session()

    with st.sidebar:
        st.markdown("### Order Tracking Help")
        st.caption("Tracking available: 12:00 PM to 10:00 PM")
        st.markdown(
            "Use any sample ID in chat:\n"
            "- `VS1001`\n"
            "- `VS1002`\n"
            "- `VS1003`\n"
            "- `VS1025`\n"
            "- `VSR2451`\n"
            "- `ODR7788`"
        )
        st.caption("Example: Track order VS1001")

    st.caption("Delivery area: Theni, Tamil Nadu, India")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_input = st.chat_input("Ask Suvai about menu, timings, delivery, and more...")
    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Suvai is preparing your response..."):
                reply = get_claude_response(user_input, st.session_state.messages[:-1])
            st.markdown(reply)

        st.session_state.messages.append({"role": "assistant", "content": reply})


if __name__ == "__main__":
    main()
