#!/usr/bin/env python3
"""
🍽️ Restaurant AI Agent — Python Console Version
================================================
An intelligent chatbot that answers customer questions about a restaurant.

Supports:
  • What's on the menu?
  • Do you reserve seats for customers?
  • What time do you open and close?
  • Do you do delivery?
  • Where are you based?
"""

import re
import sys
from datetime import datetime


# ============================================================
#  RESTAURANT CONFIGURATION — Edit this data for your restaurant
# ============================================================
RESTAURANT = {
    "name": "La Bella Italia",
    "tagline": "Authentic Italian cuisine since 1995",
    "address": "Shop number 2, 123 Street , Model Colony Karachi ",
    "phone": "+92 - 317-8561-512",
    "email": "info@labellaitalia.com",
    "website": "www.labellaitalia.com",

    "hours": {
        "Monday":     "11:00 AM – 10:00 PM",
        "Tuesday":    "11:00 AM – 10:00 PM",
        "Wednesday":  "11:00 AM – 10:00 PM",
        "Thursday":   "11:00 AM – 11:00 PM",
        "Friday":     "11:00 AM – 12:00 AM",
        "Saturday":   "10:00 AM – 12:00 AM",
        "Sunday":     "10:00 AM –  9:00 PM",
    },

    "reservations": {
        "available": True,
        "method": "Online via our website or by phone",
        "note": "We recommend booking at least 24 hours in advance "
                "for dinner slots. Groups of 6+ require a reservation.",
        "phone_book": "Call us at +1 (212) 555-0199 to reserve",
    },

    "delivery": {
        "available": True,
        "partners": ["UberEats", "DoorDash", "Grubhub"],
        "own_service": "Call the restaurant directly for free delivery "
                       "within 3 miles (min. order $25)",
        "area": "Within 5 miles of our Downtown location",
        "fee": "$3.99 delivery fee (waived for orders over $40)",
    },

    "menu": {
        "categories": [
            {
                "name": "🍕 Starters & Antipasti",
                "items": [
                    ("Bruschetta Classica", 9.50,
                     "Toasted ciabatta with fresh tomatoes, basil & olive oil"),
                    ("Calamari Fritti", 12.00,
                     "Crispy fried calamari with marinara & lemon aioli"),
                    ("Caprese Salad", 11.00,
                     "Fresh mozzarella, tomato, basil, balsamic glaze"),
                    ("Garlic Bread with Cheese", 7.50,
                     "Toasted sourdough with melted mozzarella & garlic butter"),
                ],
            },
            {
                "name": "🍝 Pasta & Risotto",
                "items": [
                    ("Spaghetti Carbonara", 16.50,
                     "Guanciale, egg yolk, pecorino romano, black pepper"),
                    ("Fettuccine Alfredo", 15.00,
                     "Classic creamy alfredo with parmesan"),
                    ("Lasagna Classica", 17.50,
                     "Layers of pasta, bolognese, béchamel & mozzarella"),
                    ("Risotto ai Funghi", 18.00,
                     "Arborio rice with wild mushrooms, truffle oil & parmesan"),
                    ("Penne Arrabbiata", 14.00,
                     "Penne in spicy tomato sauce with garlic & chili"),
                ],
            },
            {
                "name": "🍕 Pizza",
                "items": [
                    ("Margherita", 13.00,
                     "San Marzano tomato, fresh mozzarella, basil"),
                    ("Pepperoni", 14.50,
                     "Classic pepperoni with mozzarella & tomato sauce"),
                    ("Quattro Formaggi", 16.00,
                     "Mozzarella, gorgonzola, fontina, parmesan"),
                    ("Prosciutto e Rucola", 17.00,
                     "Prosciutto crudo, arugula, shaved parmesan & cherry tomatoes"),
                ],
            },
            {
                "name": "🥩 Main Courses",
                "items": [
                    ("Chicken Parmigiana", 18.50,
                     "Breaded chicken breast, marinara, melted mozzarella, "
                     "served with spaghetti"),
                    ("Grilled Salmon", 22.00,
                     "Atlantic salmon with lemon butter sauce & roasted vegetables"),
                    ("Veal Marsala", 24.00,
                     "Tender veal scaloppini in marsala wine sauce with mushrooms"),
                ],
            },
            {
                "name": "🥗 Salads & Sides",
                "items": [
                    ("Caesar Salad", 11.00,
                     "Romaine, parmesan, croutons, classic caesar dressing"),
                    ("Mixed Green Salad", 9.00,
                     "Arugula, spinach, cherry tomatoes, balsamic vinaigrette"),
                    ("French Fries", 5.50,
                     "Crispy golden fries with truffle salt & aioli"),
                ],
            },
            {
                "name": "🍰 Desserts",
                "items": [
                    ("Tiramisu", 9.00,
                     "Classic Italian tiramisu with mascarpone & espresso"),
                    ("Panna Cotta", 8.50,
                     "Vanilla panna cotta with berry compote"),
                    ("Gelato (3 scoops)", 7.00,
                     "Choose from vanilla, chocolate, strawberry, pistachio"),
                    ("Cannoli Siciliani", 8.00,
                     "Crispy pastry shells filled with sweet ricotta & chocolate chips"),
                ],
            },
            {
                "name": "🍷 Drinks",
                "items": [
                    ("Espresso", 3.50, "Single shot"),
                    ("Cappuccino", 4.50, "With steamed milk foam"),
                    ("Soft Drinks", 2.50, "Coke, Sprite, Fanta, Ginger Ale"),
                    ("House Wine (glass)", 8.00, "Red or white — ask your server"),
                    ("San Pellegrino (1L)", 5.00, "Sparkling mineral water"),
                ],
            },
        ],
    },
}


# ============================================================
#  HELPER FUNCTIONS
# ============================================================

def get_current_day_hours() -> tuple:
    """Return today's day name and hours string."""
    days = ["Monday", "Tuesday", "Wednesday",
            "Thursday", "Friday", "Saturday", "Sunday"]
    today = days[datetime.now().weekday()]
    hours = RESTAURANT["hours"].get(today, "Closed")
    return today, hours


def normalize(text: str) -> str:
    """Lowercase, remove punctuation except spaces, strip."""
    return re.sub(r"[^a-z0-9\s]", "", text.lower()).strip()


# ============================================================
#  FORMATTERS (build the bot's reply strings)
# ============================================================

def format_about() -> str:
    day, hours = get_current_day_hours()
    r = RESTAURANT
    return (
        f"🍽️ Welcome to {r['name']}!\n"
        f"{r['tagline']}\n\n"
        f"📍 {r['address']}\n"
        f"⏰ Today ({day}): {hours}\n"
        f"📞 {r['phone']}\n\n"
        f"I can help you with:\n"
        f"  • 🍕 What's on the menu?\n"
        f"  • 📅 Reservations\n"
        f"  • ⏰ Opening hours\n"
        f"  • 🛵 Delivery info\n"
        f"  • 📍 Our location\n\n"
        f"How can I assist you?"
    )


def format_short_menu() -> str:
    r = RESTAURANT
    lines = [f"Here's what's on our menu at {r['name']}:\n"]
    for cat in r["menu"]["categories"]:
        lines.append(f"▸ {cat['name']}")
        for name, price, _ in cat["items"]:
            lines.append(f"  • {name} — ${price:.2f}")
        lines.append("")
    lines.append("Want more details on any item? Just ask! 🍽️")
    return "\n".join(lines)


def format_full_menu() -> str:
    r = RESTAURANT
    lines = [f"Here's our full menu at {r['name']}:\n"]
    for cat in r["menu"]["categories"]:
        lines.append(f"▸ {cat['name']}")
        for name, price, desc in cat["items"]:
            lines.append(f"  • {name} — ${price:.2f}")
            lines.append(f"    {desc}")
        lines.append("")
    lines.append(f"📞 Call us at {r['phone']} or visit our website for daily specials!")
    return "\n".join(lines)


def format_hours() -> str:
    r = RESTAURANT
    today, _ = get_current_day_hours()
    lines = [f"⏰ {r['name']} — Operating Hours\n"]
    for day, hrs in r["hours"].items():
        marker = " ← Today" if day == today else ""
        lines.append(f"{day}: {hrs}{marker}")
    lines.append(f"\n📍 {r['address']}")
    lines.append(f"📞 {r['phone']}")
    return "\n".join(lines)


def format_reservation() -> str:
    r = RESTAURANT["reservations"]
    if not r["available"]:
        return ("❌ We currently do not accept reservations. "
                "It's first-come, first-served!")
    return (
        "✅ Yes, we accept reservations!\n\n"
        f"📌 {r['method']}\n"
        f"📝 {r['note']}\n"
        f"📞 {r['phone_book']}\n\n"
        "We look forward to serving you! 🍝"
    )


def format_delivery() -> str:
    d = RESTAURANT["delivery"]
    if not d["available"]:
        return ("❌ Sorry, we currently do not offer delivery. "
                "But you're welcome to dine in or order takeout!")
    lines = ["🛵 Yes, we deliver!\n"]
    lines.append(f"📍 Delivery area: {d['area']}")
    lines.append(f"💰 {d['fee']}\n")
    lines.append("Order through:")
    for p in d["partners"]:
        lines.append(f"  • {p}")
    if d["own_service"]:
        lines.append(f"\n📞 Direct: {d['own_service']}")
    return "\n".join(lines)


def format_location() -> str:
    r = RESTAURANT
    return (
        f"📍 Where to find us\n\n"
        f"{r['name']}\n"
        f"{r['address']}\n\n"
        f"📞 {r['phone']}\n"
        f"✉️ {r['email']}\n"
        f"🌐 {r['website']}\n\n"
        "🅿️ Free parking available in the lot behind the restaurant.\n"
        "🚇 Nearest subway: Downtown Station (2 blocks away)"
    )


def format_recommendations() -> str:
    return (
        "🔥 Our Most Popular Dishes:\n\n"
        "⭐ Top 5 Customer Favorites:\n"
        "  1. Spaghetti Carbonara — $16.50\n"
        "  2. Margherita Pizza — $13.00\n"
        "  3. Chicken Parmigiana — $18.50\n"
        "  4. Tiramisu — $9.00\n"
        "  5. Bruschetta Classica — $9.50\n\n"
        "🍷 Pair with a glass of our House Wine ($8.00) for the perfect meal!"
    )


def format_todays_special() -> str:
    day, hours = get_current_day_hours()
    return (
        f"📅 Today is {day}\n"
        f"⏰ We're open: {hours}\n\n"
        "🌟 Today's Chef Special:\n"
        "  • Grilled Salmon with lemon butter sauce & roasted vegetables — $22.00\n"
        "  • Featured Dessert: Tiramisu — $9.00\n\n"
        "🍷 Happy Hour (Mon–Fri, 4–6 PM): 50% off select wines and appetizers!"
    )


# ============================================================
#  NLP INTENT MATCHING
# ============================================================

def match_intent(user_text: str) -> str:
    """
    Return an intent key based on what the user typed.
    If a direct string is returned (e.g. contact info),
    it will be used as the response directly.
    """
    text = normalize(user_text)

    # --- Greetings / About ---
    if re.match(r"^(hi|hello|hey|good\s(morning|afternoon|evening)"
                r"|what'?s up|yo|sup)", text):
        return "about"

    # --- Menu questions ---
    # "what do we have", "what's on the menu", "menu", "food", etc.
    menu_patterns = [
        r"\b(menu|food|eat|item|dish|meal|special|categories?|thing)\b",
        r"what.*(have|serve|offer)",
        r"what.*we.*have",
        r"what do you have",
        r"what (is|are).*(menu|food|dish)",
        r"show.*menu",
        r"list.*(item|dish|food)",
    ]
    if any(re.search(p, text) for p in menu_patterns):
        # If user asked for "detailed" / "full" / "everything"
        if re.search(r"\b(detailed|full|all|everything|complete)\b", text) and \
           re.search(r"\b(menu|item|dish|food)\b", text):
            return "menu_detailed"
        return "menu"

    # --- Recommendations / Popular ---
    if re.search(r"\b(recommend|popular|favorite|best|must.?try"
                 r"|signature|top|suggestion|what.*good|what should i)\b", text):
        return "recommendations"

    # --- Today's Special ---
    if re.search(r"\btoday'?s?\s*(special|offer|deal)\b", text) or \
       re.search(r"\bspecial\b.*\btoday\b", text) or \
       re.search(r"\bwhat'?s?\s*new\b", text):
        return "todays_special"

    # --- Price / Cost ---
    if re.search(r"\bhow much|price|cost|cheap|expensive|worth|dollar|\$\d", text):
        return "menu"

    # --- Hours ---
    # "what time we open and close", "hours", "open", "close"
    if re.search(r"\b(hour|time|open|close|when|what time|operation)\b", text) and \
       not re.search(r"\b(reserve|reservation|book|table)\b", text):
        return "hours"

    # --- Reservations ---
    # "do we reserve seat for customer", "book a table", etc.
    if re.search(r"\b(reserve|reservation|book|table|seat|booking"
                 r"|do you.*(reserve|seat|book|take.*reserv)"
                 r"|can.*(reserve|book|seat))\b", text):
        return "reservation"

    # --- Delivery ---
    # "do we do delivery", "delivery", "takeout"
    if re.search(r"\b(delivery|deliver|door.?dash|ubereats|grubhub"
                 r"|takeout|take.?out|order|food.*come|bring|home"
                 r"|get.*delivered)\b", text):
        return "delivery"

    # --- Location ---
    # "where are we based", "address", "location"
    if re.search(r"\b(location|address|where|based|located|found"
                 r"|come.*(to|find)|directions|map|area|neighborhood)\b", text):
        return "location"

    # --- Contact / Phone ---
    if re.search(r"\b(phone|call|contact|number|reach|text|whatsapp|email)\b", text):
        r = RESTAURANT
        return (f"📞 You can reach {r['name']} at:\n"
                f"  • Phone: {r['phone']}\n"
                f"  • Email: {r['email']}\n"
                f"  • Website: {r['website']}\n\n"
                "We're happy to help!")

    # --- About the restaurant ---
    if re.search(r"\b(about|who|story|history|owner|chef|since)\b", text):
        return "about"

    # --- Fallback ---
    return "fallback"


def get_response(intent: str, user_text: str) -> str:
    """Map intent string to formatted response."""
    intent_map = {
        "about": format_about,
        "menu": format_short_menu,
        "menu_detailed": format_full_menu,
        "recommendations": format_recommendations,
        "todays_special": format_todays_special,
        "hours": format_hours,
        "reservation": format_reservation,
        "delivery": format_delivery,
        "location": format_location,
    }

    if intent in intent_map:
        return intent_map[intent]()

    # Fallback — check for thanks / bye
    text = normalize(user_text)
    if re.search(r"\b(thank|thanks|thx|ty|appreciate|grateful)\b", text):
        return (f"😊 You're welcome! Let me know if you have any other questions "
                f"about {RESTAURANT['name']}. Buon appetito! 🍝")

    if re.search(r"\b(bye|goodbye|see you|cya|bye bye|later)\b", text):
        return (f"Arrivederci! 🍕 Have a wonderful day! Feel free to come back "
                f"anytime you have questions about {RESTAURANT['name']}.")

    # Generic unrecognized
    return (
        "I'm not sure I understood that. Here's what I can help you with:\n\n"
        "  🍕 What's on the menu? — See our full menu\n"
        "  📅 Book a table? — Reservation info\n"
        "  ⏰ Open / Close times? — Operating hours\n"
        "  🛵 Delivery? — Delivery options\n"
        "  📍 Your location? — Where to find us\n\n"
        "Just type your question! 😊"
    )


# ============================================================
#  INTERACTIVE CONSOLE CHAT
# ============================================================

def print_header():
    """Print a nice header / welcome screen."""
    name = RESTAURANT["name"]
    line = "=" * 60
    print()
    print(line)
    print(f"  🍽️  {name} — AI Restaurant Agent")
    print(line)
    print(f"  {RESTAURANT['tagline']}")
    print(f"  📍 {RESTAURANT['address']}")
    print(f"  📞 {RESTAURANT['phone']}")
    print(line)
    print("  Type your question below, or type 'quit' / 'exit' to leave.")
    print(line)
    print()

    # Show welcome message
    day, hours = get_current_day_hours()
    print(f"👋 Buongiorno! Welcome to {name}!")
    print("I'm your AI assistant. Ask me about:\n")
    print("  🍕 Our menu & dishes")
    print("  📅 Making a reservation")
    print("  ⏰ Opening hours")
    print("  🛵 Delivery options")
    print("  📍 Our location")
    print()
    print("(Or just type a question below!) 😊")
    print("-" * 60)
    print()


def main():
    print_header()

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nGrazie! Arrivederci! 🍕")
            sys.exit(0)

        if not user_input:
            continue

        # Check for exit commands
        if user_input.lower() in ("quit", "exit", "q", "bye", "goodbye"):
            print(f"\n🤖 AI Agent: {get_response('fallback', 'bye')}\n")
            break

        # Match intent and generate response
        intent = match_intent(user_input)

        # If match_intent returned a direct string (contact), use it
        if intent.startswith("📞"):
            response = intent
        else:
            response = get_response(intent, user_input)

        print(f"\n🤖 AI Agent: {response}\n")
        print("-" * 60)
        print()


import streamlit as st

# --- ADD THIS AT THE VERY BOTTOM (replace your main() function) ---

def streamlit_app():
    st.title("🍽️ La Bella Italia — AI Restaurant Agent")
    st.caption("Authentic Italian cuisine since 1995")

    # Keep chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
        # Show welcome message on first load
        welcome = format_about()
        st.session_state.messages.append({
            "role": "assistant",
            "content": welcome
        })

    # Show all previous messages
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            with st.chat_message("user"):
                st.write(msg["content"])
        else:
            with st.chat_message("assistant"):
                st.write(msg["content"])

    # Get user input
    user_input = st.chat_input("Ask me anything about our restaurant...")

    if user_input:
        # Show user message
        with st.chat_message("user"):
            st.write(user_input)
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        # Get bot response
        intent = match_intent(user_input)
        if intent.startswith("📞"):
            response = intent
        else:
            response = get_response(intent, user_input)

        # Show bot response
        with st.chat_message("assistant"):
            st.write(response)
        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })


# Replace old  if __name__ == "__main__": block with this
if __name__ == "__main__":
    streamlit_app()