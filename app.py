import streamlit as st
import json
import random
from datetime import datetime

# ─────────────────────────────────────────────
# SoleilAI — AI Tourist Concierge for the South of France
# Target: International tourists visiting Marseille & Provence
# ─────────────────────────────────────────────

# Page config
st.set_page_config(
    page_title="SoleilAI — Your South of France Concierge",
    page_icon="☀️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ─────────────── Custom CSS ───────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=Source+Sans+3:wght@300;400;500;600&display=swap');

/* Global */
.stApp {
    background: linear-gradient(175deg, #0a1628 0%, #112240 40%, #1a3a5c 70%, #2a5f8f 100%);
}

/* Header */
.soleil-header {
    text-align: center;
    padding: 2.5rem 1rem 1.5rem;
    margin-bottom: 1rem;
}
.soleil-header h1 {
    font-family: 'Playfair Display', serif;
    font-size: 3rem;
    font-weight: 700;
    background: linear-gradient(135deg, #F4A261 0%, #E9C46A 40%, #F4A261 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0;
    letter-spacing: 0.02em;
}
.soleil-subtitle {
    font-family: 'Source Sans 3', sans-serif;
    color: #a8c4db;
    font-size: 1.05rem;
    font-weight: 300;
    margin-top: 0.3rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}
.soleil-divider {
    width: 60px;
    height: 2px;
    background: linear-gradient(90deg, transparent, #F4A261, transparent);
    margin: 1rem auto 0;
}

/* Chat messages */
.stChatMessage {
    font-family: 'Source Sans 3', sans-serif !important;
    border-radius: 12px !important;
    border: 1px solid rgba(255,255,255,0.06) !important;
    background: rgba(255,255,255,0.03) !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #0d1f3c;
    border-right: 1px solid rgba(244,162,97,0.15);
}
section[data-testid="stSidebar"] .stMarkdown {
    font-family: 'Source Sans 3', sans-serif;
}

/* Input */
.stChatInput > div {
    border-color: rgba(244,162,97,0.3) !important;
    background: rgba(255,255,255,0.04) !important;
}

/* Quick action buttons */
.quick-btn {
    display: inline-block;
    padding: 0.5rem 1rem;
    margin: 0.3rem;
    border-radius: 20px;
    background: rgba(244,162,97,0.12);
    border: 1px solid rgba(244,162,97,0.25);
    color: #E9C46A;
    font-family: 'Source Sans 3', sans-serif;
    font-size: 0.85rem;
    cursor: pointer;
    transition: all 0.2s;
}
.quick-btn:hover {
    background: rgba(244,162,97,0.25);
}

/* Info cards */
.info-card {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(244,162,97,0.15);
    border-radius: 12px;
    padding: 1.2rem;
    margin: 0.8rem 0;
    font-family: 'Source Sans 3', sans-serif;
}
.info-card h4 {
    color: #F4A261;
    font-family: 'Playfair Display', serif;
    margin: 0 0 0.5rem 0;
}
.info-card p {
    color: #c4d4e4;
    margin: 0;
    font-size: 0.95rem;
    line-height: 1.5;
}
</style>
""", unsafe_allow_html=True)

# ─────────────── Knowledge Base ───────────────
KNOWLEDGE_BASE = {
    "restaurants": [
        {"name": "Chez Étienne", "type": "Pizza / Provençal", "area": "Le Panier", "price": "€€", "tip": "Cash only. Their wood-fired pizza with anchovies is legendary among locals."},
        {"name": "Le Petit Nice", "type": "Fine dining / Seafood", "area": "Corniche", "price": "€€€€", "tip": "3 Michelin stars. Book 3 weeks ahead. The bouillabaisse tasting menu is extraordinary."},
        {"name": "La Mercerie", "type": "Modern bistro", "area": "Noailles", "price": "€€", "tip": "Farm-to-table, small menu that changes daily. Excellent natural wines."},
        {"name": "Le Café des Épices", "type": "Creative Mediterranean", "area": "Le Panier", "price": "€€", "tip": "Tiny spot near the Vieille Charité. The lunch formula is great value."},
        {"name": "AM par Alexandre Mazzia", "type": "Haute cuisine", "area": "Castellane", "price": "€€€€", "tip": "2 Michelin stars. A multi-sensory journey — expect 20+ small courses."},
        {"name": "Le Cours en Vert", "type": "Vegetarian", "area": "Cours Julien", "price": "€", "tip": "Best veggie spot in Marseille, cozy courtyard terrace."},
    ],
    "attractions": [
        {"name": "Calanques National Park", "area": "South of Marseille", "type": "Nature / Hiking", "tip": "Start with Calanque de Sugiton (1h hike). Go before 9am in summer to avoid closures due to fire risk."},
        {"name": "MuCEM", "area": "Vieux-Port", "type": "Museum", "tip": "Free rooftop terrace with stunning harbour views. The architecture alone is worth the visit."},
        {"name": "Notre-Dame de la Garde", "area": "Hilltop", "type": "Landmark", "tip": "Take the bus 60 up, walk down. Best sunset views of the entire city."},
        {"name": "Le Panier", "area": "Old Town", "type": "Neighbourhood", "tip": "Wander without a map. Street art, artisan shops, and the best atmosphere in Marseille."},
        {"name": "Château d'If", "area": "Frioul Islands", "type": "Historic site", "tip": "20-min ferry from Vieux-Port. Made famous by 'The Count of Monte Cristo'. Combine with Frioul for swimming."},
        {"name": "Cours Julien", "area": "City centre", "type": "Neighbourhood", "tip": "Marseille's creative quarter. Vintage shops, street art, and the best café terraces."},
    ],
    "daytrips": [
        {"name": "Cassis", "distance": "30 min", "tip": "Charming fishing village. Take a boat tour of the calanques from the port. Try the local white wine."},
        {"name": "Aix-en-Provence", "distance": "35 min", "tip": "Elegant university town. Walk the Cours Mirabeau, visit Cézanne's studio, explore the morning markets."},
        {"name": "Avignon", "distance": "1h15", "tip": "The Papal Palace is magnificent. Cross the famous bridge, then have lunch in the walled city."},
        {"name": "Gordes & Sénanque Abbey", "distance": "1h30", "tip": "The lavender fields at the abbey bloom late June to mid-July. Gordes is one of the most beautiful villages in France."},
        {"name": "Saint-Rémy-de-Provence", "distance": "1h15", "tip": "Van Gogh country. Peaceful, with excellent Wednesday morning market and Roman ruins at Glanum."},
    ],
    "practical": {
        "transport": "Buy a reloadable RTM card for metro/bus/tram (€1.70/ride). For calanques and daytrips, rent a car or use BlaBlaCar. Gare Saint-Charles connects to Aix (25 min), Nice (2.5h), Paris (3h TGV).",
        "safety": "Marseille is safe for tourists in central areas. Keep an eye on belongings at Vieux-Port and on the metro. Avoid La Castellane and northern suburbs at night.",
        "weather": "Mediterranean climate: hot dry summers (28-32°C), mild winters (8-12°C). Mistral wind can make spring feel cooler than expected. Best months: May, June, September, October.",
        "language": "Most restaurant staff in central areas speak basic English. Learning 'Bonjour', 'S'il vous plaît', and 'Merci' goes a long way. Locals genuinely appreciate the effort.",
    },
}

WELCOME_SUGGESTIONS = [
    "🍽️ Where should I eat tonight?",
    "🏖️ Best beaches near Marseille?",
    "🥾 How do I visit the Calanques?",
    "🗓️ Plan a 3-day itinerary",
    "🚗 Best day trips from Marseille?",
    "🌅 Where to watch the sunset?",
]


def build_context():
    """Build a context string from the knowledge base for the AI to reference."""
    ctx = "SOLEILAI KNOWLEDGE BASE — South of France Tourism\n\n"

    ctx += "== RESTAURANTS IN MARSEILLE ==\n"
    for r in KNOWLEDGE_BASE["restaurants"]:
        ctx += f"- {r['name']} ({r['type']}, {r['area']}, {r['price']}): {r['tip']}\n"

    ctx += "\n== TOP ATTRACTIONS ==\n"
    for a in KNOWLEDGE_BASE["attractions"]:
        ctx += f"- {a['name']} ({a['type']}, {a['area']}): {a['tip']}\n"

    ctx += "\n== DAY TRIPS FROM MARSEILLE ==\n"
    for d in KNOWLEDGE_BASE["daytrips"]:
        ctx += f"- {d['name']} ({d['distance']}): {d['tip']}\n"

    ctx += "\n== PRACTICAL INFO ==\n"
    for key, val in KNOWLEDGE_BASE["practical"].items():
        ctx += f"- {key.upper()}: {val}\n"

    return ctx


SYSTEM_PROMPT = f"""You are SoleilAI, a warm and knowledgeable AI concierge specializing in tourism in the South of France, with deep expertise in Marseille and Provence.

Your personality:
- Friendly, enthusiastic, and genuinely passionate about the region
- You speak like a well-traveled local friend — knowledgeable but never pretentious
- You give specific, actionable recommendations (not vague generalities)
- You add insider tips that only a local would know
- You use occasional French words naturally (with translations)
- You keep responses concise but rich — aim for 150-250 words unless asked for more detail

Your knowledge:
{build_context()}

Guidelines:
- Always recommend specific places with concrete details (names, areas, price range)
- When suggesting an itinerary, include timing, logistics, and practical tips
- If asked about something outside your knowledge base, say so honestly and suggest what you DO know
- For restaurants, always mention the price range and any booking advice
- For activities, mention the best time of day/year and any access restrictions
- Proactively warn about common tourist mistakes (e.g., Calanques fire closures in summer)
- End responses with a related follow-up suggestion when natural

Current date: {datetime.now().strftime('%B %d, %Y')}
"""


# ─────────────── Sidebar ───────────────
with st.sidebar:
    st.markdown("### ☀️ About SoleilAI")
    st.markdown("""
    **SoleilAI** is your AI-powered travel concierge for the **South of France**.

    Built for international travelers visiting Marseille and Provence, SoleilAI provides personalized recommendations, insider tips, and curated itineraries.

    ---
    **Positioning:**
    *For international travelers visiting the South of France, SoleilAI is the multilingual AI concierge that turns every trip into an authentic local experience.*

    ---
    **How to use:**
    Ask me anything about restaurants, attractions, day trips, practical tips, or let me plan your itinerary!
    """)
    st.markdown("---")
    st.markdown("*KEDGE Business School — AI-Driven Marketing Strategy*")
    st.markdown("*STP Analysis: Targeting International Tourists*")


# ─────────────── Header ───────────────
st.markdown("""
<div class="soleil-header">
    <h1>☀️ SoleilAI</h1>
    <div class="soleil-subtitle">Your AI Concierge for the South of France</div>
    <div class="soleil-divider"></div>
</div>
""", unsafe_allow_html=True)

# ─────────────── Session State ───────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

if "greeted" not in st.session_state:
    st.session_state.greeted = False

# ─────────────── Display Messages ───────────────
if not st.session_state.greeted:
    welcome = (
        "Bonjour! 👋 Welcome to **SoleilAI**, your personal concierge for Marseille and the South of France.\n\n"
        "I can help you with restaurant recommendations, must-see attractions, day trip planning, "
        "practical travel tips, and custom itineraries tailored to your interests.\n\n"
        "**What would you like to explore?**"
    )
    st.session_state.messages.append({"role": "assistant", "content": welcome})
    st.session_state.greeted = True

for msg in st.session_state.messages:
    with st.chat_message(msg["role"], avatar="☀️" if msg["role"] == "assistant" else None):
        st.markdown(msg["content"])

# ─────────────── Quick Suggestions ───────────────
if len(st.session_state.messages) <= 1:
    cols = st.columns(3)
    for i, suggestion in enumerate(WELCOME_SUGGESTIONS):
        col = cols[i % 3]
        if col.button(suggestion, key=f"sug_{i}", use_container_width=True):
            st.session_state.messages.append({"role": "user", "content": suggestion})
            st.rerun()


# ─────────────── Response Generator ───────────────
def generate_response(user_input: str) -> str:
    """
    Generate a concierge response using keyword matching and the knowledge base.
    This version works WITHOUT any API key — fully self-contained.
    For a production version, you would connect this to an LLM API.
    """
    user_lower = user_input.lower()
    response_parts = []

    # --- Restaurant queries ---
    if any(word in user_lower for word in ["eat", "restaurant", "food", "dinner", "lunch", "dine", "cuisine", "hungry", "meal", "pizza", "seafood", "vegetarian", "vegan"]):
        # Check for specific preferences
        if any(w in user_lower for w in ["cheap", "budget", "affordable", "inexpensive"]):
            picks = [r for r in KNOWLEDGE_BASE["restaurants"] if r["price"] in ["€", "€€"]]
        elif any(w in user_lower for w in ["fancy", "fine", "luxury", "special", "michelin", "upscale"]):
            picks = [r for r in KNOWLEDGE_BASE["restaurants"] if r["price"] in ["€€€€"]]
        elif "vegetarian" in user_lower or "vegan" in user_lower:
            picks = [r for r in KNOWLEDGE_BASE["restaurants"] if "veget" in r["type"].lower()]
        else:
            picks = random.sample(KNOWLEDGE_BASE["restaurants"], min(3, len(KNOWLEDGE_BASE["restaurants"])))

        response_parts.append("Here are my top picks for you:\n")
        for r in picks:
            response_parts.append(f"**{r['name']}** — {r['type']} · {r['area']} · {r['price']}")
            response_parts.append(f"  *💡 Insider tip: {r['tip']}*\n")

        response_parts.append("\nWould you like me to suggest more options, or help you plan dinner with a specific vibe in mind? 🍷")
        return "\n".join(response_parts)

    # --- Attractions ---
    if any(word in user_lower for word in ["see", "visit", "attraction", "sightseeing", "museum", "landmark", "things to do", "explore", "what to do"]):
        picks = random.sample(KNOWLEDGE_BASE["attractions"], min(3, len(KNOWLEDGE_BASE["attractions"])))
        response_parts.append("Here are some must-visit spots:\n")
        for a in picks:
            response_parts.append(f"**{a['name']}** — {a['type']} · {a['area']}")
            response_parts.append(f"  *💡 {a['tip']}*\n")
        response_parts.append("\nWant me to build a full itinerary around these, or are you looking for something specific? 🗺️")
        return "\n".join(response_parts)

    # --- Calanques ---
    if any(word in user_lower for word in ["calanque", "calanques", "hike", "hiking", "nature", "trail"]):
        cal = next(a for a in KNOWLEDGE_BASE["attractions"] if "Calanques" in a["name"])
        return (
            f"The **Calanques National Park** is absolutely stunning — think dramatic white limestone cliffs plunging into turquoise water. 🏔️\n\n"
            f"**Getting there:** Take bus 21 to Luminy from Castellane metro station (20 min). From there, it's a 30-45 min hike to the first calanque.\n\n"
            f"**Best starting point:** Calanque de Sugiton — about 1 hour round trip, stunning views, and a rocky beach to cool off.\n\n"
            f"**⚠️ Important:** In summer (June–September), access is often **restricted due to fire risk** when the Mistral wind blows. "
            f"Check the official website the morning of your visit. Go early (before 9am) to beat both crowds and potential closures.\n\n"
            f"**What to bring:** Water (at least 1.5L per person), sun protection, good shoes (no flip-flops!), and a swimsuit.\n\n"
            f"Shall I suggest a full-day Calanques itinerary, or pair it with a seaside lunch spot? 🌊"
        )

    # --- Beaches ---
    if any(word in user_lower for word in ["beach", "swim", "swimming", "sea", "coast", "plage"]):
        return (
            "Marseille has some fantastic spots to enjoy the Mediterranean! 🏖️\n\n"
            "**In the city:**\n"
            "- **Plage des Catalans** — The closest beach to the center (10 min walk from Vieux-Port). Small, lively, and perfect for a quick swim.\n"
            "- **Plage du Prado** — Larger, family-friendly beaches along the Corniche. Easy access by bus 83.\n\n"
            "**Worth the trip:**\n"
            "- **Calanque de Sormiou** — Crystal-clear water in a stunning cove. Drive or hike (45 min). Has a seasonal restaurant right on the water.\n"
            "- **Cassis beaches** — The charming village of Cassis (30 min by car) has lovely pebbly beaches and boat tours of the calanques.\n\n"
            "**Pro tip:** The water is clearest in the morning. Bring water shoes — most beaches here are rocky, not sandy!\n\n"
            "Want recommendations for beachside restaurants or snorkeling spots? 🐠"
        )

    # --- Day trips ---
    if any(word in user_lower for word in ["day trip", "daytrip", "excursion", "outside", "around", "nearby", "drive", "cassis", "aix", "avignon", "gordes", "lavender"]):
        response_parts.append("The South of France is perfect for day trips from Marseille! 🚗\n")
        for d in KNOWLEDGE_BASE["daytrips"]:
            response_parts.append(f"**{d['name']}** — {d['distance']} from Marseille")
            response_parts.append(f"  *💡 {d['tip']}*\n")
        response_parts.append("\nI can plan a detailed day-by-day itinerary for any of these — just tell me how many days you have! 📅")
        return "\n".join(response_parts)

    # --- Sunset ---
    if any(word in user_lower for word in ["sunset", "view", "panorama", "viewpoint", "photo"]):
        return (
            "Oh, you're in for a treat — Marseille sunsets are absolutely magical! 🌅\n\n"
            "**My top 3 sunset spots:**\n\n"
            "1. **Notre-Dame de la Garde** — The highest point in the city. 360° panorama over the harbour, islands, and mountains. Take bus 60 up.\n\n"
            "2. **Vallon des Auffes** — A tiny, hidden fishing port tucked under the Corniche Kennedy bridge. Grab a pastis at a harbourside bar and watch the sky turn pink. Pure Marseille.\n\n"
            "3. **Frioul Islands** — Take the last ferry back from Château d'If and watch the sunset over Marseille's skyline from the water. Unforgettable.\n\n"
            "**Bonus:** The rooftop terrace at MuCEM is free to access and faces west — perfect for golden hour photos.\n\n"
            "Want me to plan a sunset evening with dinner afterwards? 🍷"
        )

    # --- Itinerary ---
    if any(word in user_lower for word in ["itinerary", "plan", "schedule", "days", "3 day", "2 day", "week", "agenda"]):
        return (
            "I'd love to plan your Marseille itinerary! Here's a suggested **3-day** plan:\n\n"
            "**Day 1 — Classic Marseille** 🏛️\n"
            "- Morning: Vieux-Port fish market → walk through Le Panier (street art, Vieille Charité)\n"
            "- Lunch: Chez Étienne (legendary pizza in Le Panier)\n"
            "- Afternoon: MuCEM museum + Fort Saint-Jean\n"
            "- Sunset: Notre-Dame de la Garde (bus 60 up, walk down via Cours Julien)\n"
            "- Dinner: La Mercerie (book ahead)\n\n"
            "**Day 2 — Calanques Adventure** 🥾\n"
            "- Early morning: Bus 21 to Luminy → hike to Sugiton (bring water + snacks)\n"
            "- Swim in the calanque\n"
            "- Late lunch: Seafood at Plage du Prado area\n"
            "- Afternoon: Relax at Plage des Catalans\n"
            "- Evening: Drinks at Cours Julien, dinner at Le Café des Épices\n\n"
            "**Day 3 — Day Trip to Cassis** 🌊\n"
            "- Drive or train to Cassis (30 min)\n"
            "- Morning: Boat tour of the calanques from Cassis port\n"
            "- Lunch: Fresh fish at the harbour\n"
            "- Afternoon: Walk Cap Canaille for dramatic cliff views\n"
            "- Return to Marseille, farewell dinner at Le Petit Nice (if budget allows!)\n\n"
            "Want me to adjust this based on your interests, budget, or travel dates? 📝"
        )

    # --- Practical info ---
    if any(word in user_lower for word in ["transport", "metro", "bus", "train", "car", "getting around", "taxi", "uber"]):
        return f"🚇 **Getting around Marseille:**\n\n{KNOWLEDGE_BASE['practical']['transport']}\n\n**Tip:** Uber works in Marseille but can be pricier than taxis for short rides. The metro has 2 lines and covers the main areas well.\n\nNeed help planning a specific route? 🗺️"

    if any(word in user_lower for word in ["safe", "safety", "danger", "scam", "pickpocket", "crime"]):
        return f"🛡️ **Safety in Marseille:**\n\n{KNOWLEDGE_BASE['practical']['safety']}\n\n**General tips:** Use the hotel safe for valuables. Don't flash expensive jewelry at Vieux-Port. Stick to well-lit areas at night. Overall, Marseille is a wonderful city — just use common big-city sense!\n\nAnything else I can help with? 😊"

    if any(word in user_lower for word in ["weather", "temperature", "rain", "sun", "climate", "when to visit", "best time"]):
        return f"🌤️ **Weather in Marseille:**\n\n{KNOWLEDGE_BASE['practical']['weather']}\n\n**What to pack:** Sunglasses and sunscreen year-round. A light jacket for Mistral wind days (even in summer it can feel cool). Comfortable walking shoes — Marseille is hilly!\n\nWant to know what events are happening during your visit? 🎉"

    if any(word in user_lower for word in ["french", "language", "speak", "english", "bonjour", "translate", "communication"]):
        return f"🗣️ **Language tips:**\n\n{KNOWLEDGE_BASE['practical']['language']}\n\n**Essential phrases:**\n- *Bonjour* — Hello (ALWAYS greet people when entering a shop/restaurant)\n- *S'il vous plaît* — Please\n- *Merci beaucoup* — Thank you very much\n- *L'addition, s'il vous plaît* — The bill, please\n- *Parlez-vous anglais ?* — Do you speak English?\n\n**Cultural tip:** Always say *Bonjour* when entering ANY shop. Not greeting is considered quite rude in France!\n\nAnything else you'd like to know? 😊"

    # --- Default / general ---
    return (
        "Great question! While I'm a specialist in Marseille and the South of France, "
        "I want to make sure I give you the best answer. 😊\n\n"
        "Here's what I can help you with:\n"
        "- 🍽️ **Restaurant recommendations** — from street food to Michelin stars\n"
        "- 🏛️ **Top attractions & hidden gems** — museums, neighborhoods, viewpoints\n"
        "- 🥾 **Calanques & nature** — hiking tips, beaches, outdoor adventures\n"
        "- 🚗 **Day trips** — Cassis, Aix, Avignon, lavender fields\n"
        "- 🗺️ **Custom itineraries** — tailored to your interests and schedule\n"
        "- 💡 **Practical tips** — transport, safety, weather, language\n\n"
        "Just ask me anything about your trip to the South of France! ☀️"
    )


# ─────────────── Chat Input ───────────────
user_input = st.chat_input("Ask me anything about the South of France...")

if user_input:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate and display response
    response = generate_response(user_input)
    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant", avatar="☀️"):
        st.markdown(response)
