"""Knowledge base for Varusanadu Suvai Restaurant support bot."""

from __future__ import annotations

from typing import Any, Dict, List


RESTAURANT_INFO: Dict[str, Any] = {
    "name": "Varusanadu Suvai Restaurant",
    "assistant_name": "Suvai",
    "food_type": "South Indian",
    "location": "Theni, Tamil Nadu, India",
    "address": {
        "line_1": "Mariamman Kovil Street",
        "line_2": "Varusanadu, Theni - 625579",
        "line_3": "Tamil Nadu, India",
        "maps_friendly": (
            "Varusanadu Suvai Restaurant, Mariamman Kovil Street, "
            "Varusanadu, Theni - 625579, Tamil Nadu, India"
        ),
    },
    "contact_number": "+91-XXXXXXXXXX",
    "hours": {
        "opening_hours": "11:00 AM to 10:30 PM",
        "delivery_hours": "12:00 PM to 10:00 PM",
    },
    "delivery": {
        "area": "Theni, Tamil Nadu, India",
        "charges": "Free delivery for orders above ₹300. A ₹30 fee applies below ₹300.",
        "estimated_time": "30 to 45 minutes based on traffic and weather conditions.",
    },
}


MENU_ITEMS: List[Dict[str, Any]] = [
    {
        "name": "Mutton Chukka",
        "price_inr": 220,
        "description": (
            "A dry-style Chettinad mutton roast made with hand-ground spices, "
            "curry leaves, and slow-cooked tender meat."
        ),
        "category": "Non-Veg",
        "dietary": "non_veg",
    },
    {
        "name": "Naatukozhi Saaru",
        "price_inr": 240,
        "description": (
            "Traditional country chicken broth with bold pepper and shallot flavors, "
            "served hot in Tamil-style home recipe."
        ),
        "category": "Non-Veg",
        "dietary": "non_veg",
    },
    {
        "name": "Parota with Chicken & Mutton Kuzhambu",
        "price_inr": 150,
        "description": (
            "Layered flaky parota paired with rich chicken and mutton kuzhambu, "
            "perfect for a hearty meal."
        ),
        "category": "Non-Veg",
        "dietary": "non_veg",
    },
    {
        "name": "Chicken Biryani",
        "price_inr": 180,
        "description": (
            "Fragrant basmati rice layered with spiced chicken and cooked dum-style "
            "for rich South Indian flavor."
        ),
        "category": "Non-Veg",
        "dietary": "non_veg",
    },
    {
        "name": "Fish Curry",
        "price_inr": 200,
        "description": (
            "Fresh fish simmered in tangy tamarind gravy with roasted spices and "
            "curry leaves."
        ),
        "category": "Non-Veg",
        "dietary": "non_veg",
    },
    {
        "name": "Chicken 65",
        "price_inr": 160,
        "description": (
            "Crispy, spicy boneless chicken fry tossed with curry leaves and "
            "traditional masala."
        ),
        "category": "Non-Veg",
        "dietary": "non_veg",
    },
    {
        "name": "Egg Dosa",
        "price_inr": 60,
        "description": (
            "Crispy dosa topped with egg, mild spices, and onions, served with "
            "chutney and sambar."
        ),
        "category": "Non-Veg",
        "dietary": "non_veg",
    },
    {
        "name": "Vegetable Biryani",
        "price_inr": 150,
        "description": (
            "Aromatic rice cooked with seasonal vegetables, mint, and house-ground "
            "biryani masala."
        ),
        "category": "Veg",
        "dietary": "veg",
    },
    {
        "name": "Masala Dosa",
        "price_inr": 60,
        "description": (
            "Golden crisp dosa filled with potato masala, served with coconut "
            "chutney and sambar."
        ),
        "category": "Veg",
        "dietary": "veg",
    },
    {
        "name": "Idli with Sambar",
        "price_inr": 40,
        "description": (
            "Soft steamed idlis served hot with flavorful sambar and fresh chutney."
        ),
        "category": "Veg",
        "dietary": "veg",
    },
    {
        "name": "Pongal",
        "price_inr": 50,
        "description": (
            "Comforting ghee pongal cooked with moong dal, pepper, cumin, and "
            "cashews."
        ),
        "category": "Veg",
        "dietary": "veg",
    },
    {
        "name": "Chapati with Kurma",
        "price_inr": 80,
        "description": (
            "Soft chapatis paired with mildly spiced mixed-vegetable kurma."
        ),
        "category": "Veg",
        "dietary": "veg",
    },
    {
        "name": "Filter Coffee",
        "price_inr": 30,
        "description": (
            "Authentic South Indian filter coffee brewed strong and served hot."
        ),
        "category": "Veg",
        "dietary": "veg",
    },
    {
        "name": "Fresh Juice",
        "price_inr": 50,
        "description": (
            "Seasonal fresh fruit juice prepared without artificial flavors."
        ),
        "category": "Veg",
        "dietary": "veg",
    },
]


FAQS: List[Dict[str, str]] = [
    {
        "question": "Can I cancel my order?",
        "answer": (
            "Yes, cancellation is possible within 5 minutes of placing the order. "
            "Once the kitchen starts preparation, cancellation may not be possible."
        ),
    },
    {
        "question": "What payment methods are accepted?",
        "answer": (
            "We accept UPI, debit cards, credit cards, net banking, and cash on delivery."
        ),
    },
    {
        "question": "Do you charge for delivery?",
        "answer": (
            "Free delivery for orders above ₹300. A delivery fee of ₹30 applies for "
            "orders below ₹300."
        ),
    },
    {
        "question": "Do you deliver outside Theni?",
        "answer": (
            "Currently, delivery is available only within Theni, Tamil Nadu, India."
        ),
    },
    {
        "question": "What are your opening hours?",
        "answer": "The restaurant is open from 11:00 AM to 10:30 PM daily.",
    },
    {
        "question": "What are your delivery hours?",
        "answer": "Delivery is available from 12:00 PM to 10:00 PM daily.",
    },
    {
        "question": "Do you have both veg and non-veg menu options?",
        "answer": (
            "Yes, we serve both veg and non-veg South Indian dishes. "
            "Veg items are marked with 🌱 and non-veg items with 🍖."
        ),
    },
    {
        "question": "What is your restaurant address?",
        "answer": (
            "Varusanadu Suvai Restaurant\n"
            "Mariamman Kovil Street\n"
            "Varusanadu, Theni - 625579\n"
            "Tamil Nadu, India"
        ),
    },
]


ORDER_TRACKING: Dict[str, Any] = {
    "enabled_hours": "12:00 PM to 10:00 PM",
    "unknown_order_response": "Please contact us directly for order status",
    "stages": [
        "Order Confirmed",
        "Being Prepared",
        "Out for Delivery",
        "Delivered",
    ],
}


def get_knowledge_base() -> Dict[str, Any]:
    """Return all support data in a structured format."""
    return {
        "restaurant": RESTAURANT_INFO,
        "menu_items": MENU_ITEMS,
        "faqs": FAQS,
        "order_tracking": ORDER_TRACKING,
    }


def get_knowledge_base_text() -> str:
    """Return formatted knowledge base text for the model prompt."""
    restaurant = RESTAURANT_INFO
    lines: List[str] = [
        f"Restaurant Name: {restaurant['name']}",
        f"Assistant Name: {restaurant['assistant_name']}",
        f"Food Type: {restaurant['food_type']}",
        f"Location: {restaurant['location']}",
        (
            "Address (Maps Friendly): "
            f"{restaurant['address']['maps_friendly']}"
        ),
        f"Opening Hours: {restaurant['hours']['opening_hours']}",
        f"Delivery Hours: {restaurant['hours']['delivery_hours']}",
        f"Delivery Area: {restaurant['delivery']['area']}",
        f"Delivery Charges: {restaurant['delivery']['charges']}",
        f"Estimated Delivery Time: {restaurant['delivery']['estimated_time']}",
        "",
        "Menu Items (use 🌱 for Veg, 🍖 for Non-Veg):",
    ]

    for item in MENU_ITEMS:
        icon = "🌱" if item["dietary"] == "veg" else "🍖"
        lines.append(
            f"- {icon} {item['name']} (₹{item['price_inr']}): {item['description']}"
        )

    lines.extend(
        [
            "",
            "Order Tracking:",
            f"- Available Hours: {ORDER_TRACKING['enabled_hours']}",
            f"- Status Stages: {', '.join(ORDER_TRACKING['stages'])}",
            f"- If Order ID Not Found: {ORDER_TRACKING['unknown_order_response']}",
            "",
            "FAQs:",
        ]
    )
    for faq in FAQS:
        lines.append(f"Q: {faq['question']}")
        lines.append(f"A: {faq['answer']}")

    return "\n".join(lines)
