import os
from datetime import date

try:
    import streamlit as st
except ImportError as error:
    raise ImportError(
        "The streamlit library is required to run this app. Install it with `pip install streamlit`."
    ) from error

HOTEL_INVENTORY = [
    {
        "name": "Urban Nest Hotel",
        "city": "Paris",
        "district": "Latin Quarter",
        "price_per_night": 118,
        "rating": 4.3,
        "reviews": 1892,
        "amenities": ["Wi-Fi", "AC", "Breakfast", "Parking", "Gym"],
        "dietary_options": ["Vegetarian", "Non-Vegetarian"],
        "availability": "Available",
        "summary": "Modern rooms with a central Paris location and a strong cost-to-comfort ratio.",
    },
    {
        "name": "Luxe Stay Retreat",
        "city": "Paris",
        "district": "Champs-Élysées",
        "price_per_night": 332,
        "rating": 4.8,
        "reviews": 824,
        "amenities": ["Wi-Fi", "AC", "Breakfast", "Pool", "Spa", "Gym"],
        "dietary_options": ["Vegetarian", "Non-Vegetarian"],
        "availability": "Limited rooms",
        "summary": "Premium service, elegant interiors, and easy access to top attractions.",
    },
    {
        "name": "Metro Comfort Inn",
        "city": "New Delhi",
        "district": "Connaught Place",
        "price_per_night": 92,
        "rating": 4.0,
        "reviews": 1430,
        "amenities": ["Wi-Fi", "AC", "Breakfast", "Parking", "Airport shuttle"],
        "dietary_options": ["Vegetarian", "Non-Vegetarian"],
        "availability": "Available",
        "summary": "A budget-friendly base for exploring Delhi with easy transit access.",
    },
    {
        "name": "Serene Valley Resort",
        "city": "Goa",
        "district": "Calangute",
        "price_per_night": 218,
        "rating": 4.6,
        "reviews": 1025,
        "amenities": ["Wi-Fi", "AC", "Breakfast", "Pool", "Spa", "Parking"],
        "dietary_options": ["Vegetarian", "Non-Vegetarian"],
        "availability": "Available",
        "summary": "Beach-adjacent resort with resort-style amenities and spacious suites.",
    },
    {
        "name": "Business Bay Suites",
        "city": "Dubai",
        "district": "Business Bay",
        "price_per_night": 180,
        "rating": 4.4,
        "reviews": 785,
        "amenities": ["Wi-Fi", "AC", "Breakfast", "Parking", "Gym"],
        "dietary_options": ["Vegetarian", "Non-Vegetarian"],
        "availability": "Available",
        "summary": "Reliable urban hotel near metro access with strong business travel support.",
    },
    {
        "name": "Cozy Riverside Lodge",
        "city": "Chiang Mai",
        "district": "Old City",
        "price_per_night": 76,
        "rating": 4.1,
        "reviews": 622,
        "amenities": ["Wi-Fi", "Breakfast", "Parking"],
        "dietary_options": ["Vegetarian", "Non-Vegetarian"],
        "availability": "Available",
        "summary": "Relaxed lodge with green views, ideal for budget-conscious travelers.",
    },
    {
        "name": "City Gateway Hotel",
        "city": "Mumbai",
        "district": "Bandra",
        "price_per_night": 142,
        "rating": 4.2,
        "reviews": 910,
        "amenities": ["Wi-Fi", "AC", "Breakfast", "Parking", "Gym"],
        "dietary_options": ["Vegetarian", "Non-Vegetarian"],
        "availability": "Available",
        "summary": "Smart urban hotel with easy access to the shopping and dining belt.",
    },
]

AMENITY_OPTIONS = [
    "Wi-Fi",
    "Parking",
    "AC",
    "Breakfast",
    "Pool",
    "Gym",
    "Spa",
    "Airport shuttle",
]

TRAVEL_BRANDS = [
    "MakeMyTrip",
    "Goibibo",
    "Agoda",
    "EaseMyTrip",
    "Trivago",
]

FLIGHT_INVENTORY = [
    {
        "airline": "Air India",
        "flight": "AI 842",
        "origin": "New Delhi",
        "destination": "Goa",
        "departure": "09:00",
        "arrival": "11:20",
        "duration": "2h 20m",
        "price": 98,
        "stops": "Non-stop",
        "class": "Economy",
    },
    {
        "airline": "IndiGo",
        "flight": "6E 321",
        "origin": "Mumbai",
        "destination": "Dubai",
        "departure": "06:45",
        "arrival": "10:55",
        "duration": "3h 10m",
        "price": 248,
        "stops": "Non-stop",
        "class": "Economy",
    },
    {
        "airline": "Vistara",
        "flight": "UK 216",
        "origin": "New Delhi",
        "destination": "Mumbai",
        "departure": "14:15",
        "arrival": "16:45",
        "duration": "2h 30m",
        "price": 112,
        "stops": "Non-stop",
        "class": "Premium Economy",
    },
    {
        "airline": "SpiceJet",
        "flight": "SG 751",
        "origin": "Bengaluru",
        "destination": "Goa",
        "departure": "12:30",
        "arrival": "13:50",
        "duration": "1h 20m",
        "price": 72,
        "stops": "Non-stop",
        "class": "Economy",
    },
    {
        "airline": "Emirates",
        "flight": "EK 512",
        "origin": "Mumbai",
        "destination": "Paris",
        "departure": "22:10",
        "arrival": "05:20",
        "duration": "9h 10m",
        "price": 682,
        "stops": "Non-stop",
        "class": "Business",
    },
]


def slugify(value: str) -> str:
    return value.lower().replace(" ", "-")


def make_booking_url(brand: str, item_type: str, slug: str) -> str:
    if brand == "MakeMyTrip":
        return f"https://www.makemytrip.com/{item_type}/{slug}.html"
    if brand == "Goibibo":
        return f"https://www.goibibo.com/{item_type}/{slug}.html"
    if brand == "Agoda":
        return f"https://www.agoda.com/search?query={slug}"
    if brand == "EaseMyTrip":
        return f"https://www.easemytrip.com/{item_type}/{slug}.html"
    if brand == "Trivago":
        return f"https://www.trivago.com/{slug}"
    return "#"


def build_booking_links(item_type: str, slug: str) -> dict:
    return {brand: make_booking_url(brand, item_type, slug) for brand in TRAVEL_BRANDS}


def categorize_price(price: int) -> str:
    if price <= 120:
        return "Low"
    if price <= 240:
        return "Medium"
    return "High"


def fetch_hotel_inventory(destination: str, checkin: date, nights: int, travelers: int):
    hotels = []
    destination_query = destination.strip().lower()

    for hotel in HOTEL_INVENTORY:
        hotel_copy = hotel.copy()
        hotel_copy["price_category"] = categorize_price(hotel_copy["price_per_night"])
        hotel_copy["slug"] = slugify(hotel_copy["name"])
        hotel_copy["booking_links"] = build_booking_links("hotels", hotel_copy["slug"])

        if destination_query and destination_query not in hotel_copy["city"].lower() and destination_query not in hotel_copy["district"].lower():
            continue

        hotels.append(hotel_copy)

    return hotels


def fetch_flight_offers(origin: str, destination: str, departure_date: date, passengers: int):
    offers = []
    origin_query = origin.strip().lower()
    destination_query = destination.strip().lower()

    for flight in FLIGHT_INVENTORY:
        if origin_query and origin_query not in flight["origin"].lower():
            continue
        if destination_query and destination_query not in flight["destination"].lower():
            continue

        flight_copy = flight.copy()
        flight_copy["slug"] = slugify(f"{flight_copy['origin']}-{flight_copy['destination']}-{flight_copy['flight']}")
        flight_copy["booking_links"] = build_booking_links("flights", flight_copy["slug"])
        offers.append(flight_copy)

    return offers


def filter_hotels(
    hotels,
    price_min,
    price_max,
    min_rating,
    selected_amenities,
    dietary_preference,
    price_category,
):
    results = []

    for hotel in hotels:
        if hotel["price_per_night"] < price_min or hotel["price_per_night"] > price_max:
            continue
        if hotel["rating"] < min_rating:
            continue
        if price_category != "All" and hotel["price_category"] != price_category:
            continue
        if dietary_preference != "Any" and dietary_preference not in hotel["dietary_options"]:
            continue
        if selected_amenities:
            if not all(item in hotel["amenities"] for item in selected_amenities):
                continue
        results.append(hotel)

    return sorted(results, key=lambda item: (item["price_category"], -item["rating"]))


def filter_flights(flights, max_price, cabin_class, preferred_airlines):
    results = []

    for flight in flights:
        if flight["price"] > max_price:
            continue
        if cabin_class != "Any" and flight["class"] != cabin_class:
            continue
        if preferred_airlines and flight["airline"] not in preferred_airlines:
            continue
        results.append(flight)

    return sorted(results, key=lambda item: item["price"])


def format_booking_markdown(booking_links: dict) -> str:
    return " | ".join(
        f"[{brand}]({url})" for brand, url in booking_links.items()
    )


def increment_travelers():
    st.session_state.travelers = min(st.session_state.travelers + 1, 10)


def decrement_travelers():
    st.session_state.travelers = max(st.session_state.travelers - 1, 1)


st.set_page_config(
    page_title="LuxeVoyage Travel Hub",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    :root {
        color-scheme: dark;
    }

    body {
        background: linear-gradient(180deg, #020617 0%, #0b1220 40%, #08132b 100%);
        color: #f8fafc;
        font-family: 'Inter', sans-serif;
    }

    .page-title {
        font-size: 3.2rem;
        margin-bottom: 0.2rem;
        letter-spacing: -0.06em;
        color: #f8fafc;
    }

    .hero-subtitle {
        color: #cbd5e1;
        font-size: 1.05rem;
        margin-top: 0.2rem;
        line-height: 1.6;
    }

    .panel {
        background: rgba(12, 20, 39, 0.95);
        border: 1px solid rgba(56, 189, 248, 0.18);
        border-radius: 24px;
        padding: 28px;
        box-shadow: 0 28px 90px rgba(15, 23, 42, 0.28);
    }

    .hotel-card,
    .flight-card {
        background: rgba(15, 23, 42, 0.92);
        border: 1px solid rgba(56, 189, 248, 0.14);
        border-radius: 22px;
        padding: 24px;
        margin-bottom: 18px;
    }

    .section-note {
        color: #94a3b8;
        line-height: 1.7;
    }

    .brand-pill {
        display: inline-block;
        margin: 0 8px 8px 0;
        padding: 8px 14px;
        border-radius: 999px;
        background: rgba(56, 189, 248, 0.14);
        color: #7dd3fc;
        font-size: 0.88rem;
    }

    .stButton>button {
        background: linear-gradient(135deg, #38bdf8, #22c55e);
        color: #0f172a;
        font-weight: 700;
        border: none;
    }

    .stSelectbox>div>div>div>select,
    .stTextInput>div>div>input,
    .stTextArea>div>div>textarea,
    .stSlider>div>div>input,
    .stRadio>div>div>label,
    .stMultiSelect>div>div>div>div {
        background: rgba(15, 23, 42, 0.92);
        color: #e2e8f0;
        border: 1px solid rgba(56, 189, 248, 0.16);
    }

    .metric-container {
        background: rgba(15, 23, 42, 0.92);
        border: 1px solid rgba(56, 189, 248, 0.14);
        border-radius: 18px;
        padding: 18px;
        margin-bottom: 16px;
        color: #f8fafc;
    }

    .filter-label {
        font-size: 0.95rem;
        color: #94a3b8;
        margin-bottom: 10px;
    }

    .traveler-counter {
        display: flex;
        justify-content: space-between;
        align-items: center;
        background: rgba(15, 23, 42, 0.95);
        border: 1px solid rgba(56, 189, 248, 0.16);
        border-radius: 18px;
        padding: 14px;
        margin-bottom: 18px;
    }

    .traveler-count {
        font-size: 1.1rem;
        font-weight: 700;
        color: #e2e8f0;
    }

    .counter-button {
        min-width: 42px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class='panel'>
        <div class='page-title'>LuxeVoyage Travel Hub</div>
        <div class='hero-subtitle'>Elegant hotel and flight planning with curated fares across MakeMyTrip, Goibibo, Agoda, EaseMyTrip and Trivago.</div>
        <div class='brand-pill'>MakeMyTrip</div>
        <div class='brand-pill'>Goibibo</div>
        <div class='brand-pill'>Agoda</div>
        <div class='brand-pill'>EaseMyTrip</div>
        <div class='brand-pill'>Trivago</div>
    </div>
    """,
    unsafe_allow_html=True,
)

if "travelers" not in st.session_state:
    st.session_state.travelers = 1

search_col, result_col = st.columns([1, 1.35], gap="large")

with search_col:
    st.markdown("<div class='panel'>", unsafe_allow_html=True)
    st.subheader("Search & filters")

    travel_mode = st.radio(
        "Plan your journey",
        ["Hotels", "Flights"],
        horizontal=True,
    )

    st.markdown("<div class='traveler-counter'>", unsafe_allow_html=True)
    col_minus, col_value, col_plus = st.columns([1, 1, 1])
    with col_minus:
        if st.button("–", key="minus_traveler", help="Remove one traveler"):
            decrement_travelers()
    with col_value:
        st.markdown(f"<div class='traveler-count'>Travelers: {st.session_state.travelers}</div>", unsafe_allow_html=True)
    with col_plus:
        if st.button("+", key="plus_traveler", help="Add one traveler"):
            increment_travelers()
    st.markdown("</div>", unsafe_allow_html=True)

    if travel_mode == "Hotels":
        destination = st.text_input("Destination", placeholder="e.g. Paris, New Delhi, Goa")
        checkin_date = st.date_input("Check-in date", value=date.today())
        nights = st.selectbox("Stay duration", [1, 2, 3, 4, 5, 6, 7, 10, 14], index=2)

        budget_min, budget_max = st.slider(
            "Price range per night",
            min_value=50,
            max_value=800,
            value=(80, 320),
            step=10,
            format="$%d",
        )

        price_category = st.selectbox("Price category", ["All", "Low", "Medium", "High"], index=0)
        min_rating = st.slider("Minimum hotel rating", 1.0, 5.0, 4.0, 0.5)
        selected_amenities = st.multiselect("Amenities", AMENITY_OPTIONS, default=["Wi-Fi", "AC"])
        dietary_preference = st.radio(
            "Dietary preference",
            ["Any", "Vegetarian", "Non-Vegetarian"],
            index=0,
            horizontal=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='panel'>", unsafe_allow_html=True)
        st.subheader("Quick notes")
        st.write("Use the filters above to refine hotels by price category, rating, amenities, and dietary support.")
        st.write("Compare multiple hotel platforms instantly and choose the stay that fits your travel style.")
        st.markdown("</div>", unsafe_allow_html=True)

    else:
        origin = st.text_input("Origin city", placeholder="e.g. New Delhi, Mumbai, Bangalore")
        destination = st.text_input("Destination city", placeholder="e.g. Goa, Paris, Dubai")
        departure_date = st.date_input("Departure date", value=date.today())

        flight_max_price = st.slider(
            "Maximum flight fare",
            min_value=50,
            max_value=1200,
            value=450,
            step=10,
            format="$%d",
        )

        cabin_class = st.selectbox(
            "Cabin class",
            ["Any", "Economy", "Premium Economy", "Business", "First"],
            index=0,
        )

        preferred_airlines = st.multiselect(
            "Preferred airlines",
            ["Air India", "IndiGo", "Vistara", "SpiceJet", "AirAsia", "Emirates", "Qatar Airways"],
            default=["Air India", "IndiGo"],
        )
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='panel'>", unsafe_allow_html=True)
        st.subheader("Quick notes")
        st.write("Search smart flight options for your route and compare fares on MakeMyTrip, Goibibo, Agoda, EaseMyTrip and Trivago.")
        st.write("A single click brings you closer to the best airline and the fastest booking experience.")
        st.markdown("</div>", unsafe_allow_html=True)

with result_col:
    st.markdown("<div class='panel'>", unsafe_allow_html=True)

    if travel_mode == "Hotels":
        st.subheader("Available hotels")

        hotel_candidates = fetch_hotel_inventory(destination, checkin_date, nights, st.session_state.travelers)
        hotel_results = filter_hotels(
            hotel_candidates,
            price_min=budget_min,
            price_max=budget_max,
            min_rating=min_rating,
            selected_amenities=selected_amenities,
            dietary_preference=dietary_preference,
            price_category=price_category,
        )

        st.markdown(
            f"<div class='metric-container'><strong>{len(hotel_results)} hotels</strong> matching your filters in {destination or 'any destination'}.</div>",
            unsafe_allow_html=True,
        )

        if not hotel_results:
            st.warning("No hotels match your current filters. Try expanding the price range or removing a filter.")
        else:
            for hotel in hotel_results:
                st.markdown("<div class='hotel-card'>", unsafe_allow_html=True)
                hotel_cols = st.columns([3, 1])
                with hotel_cols[0]:
                    st.markdown(f"### {hotel['name']}")
                    st.markdown(f"**{hotel['district']}, {hotel['city']}**")
                    st.write(hotel["summary"])
                    st.markdown(
                        f"**Amenities:** {', '.join(hotel['amenities'])}<br>"
                        f"**Dietary:** {', '.join(hotel['dietary_options'])}<br>"
                        f"**Availability:** {hotel['availability']}",
                        unsafe_allow_html=True,
                    )
                with hotel_cols[1]:
                    st.metric("Rating", f"{hotel['rating']}/5", delta=f"{hotel['reviews']} reviews")
                    st.markdown(f"**${hotel['price_per_night']} / night**")
                    st.markdown(format_booking_markdown(hotel["booking_links"]), unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)

    else:
        st.subheader("Available flights")

        flight_candidates = fetch_flight_offers(origin, destination, departure_date, st.session_state.travelers)
        flight_results = filter_flights(
            flight_candidates,
            max_price=flight_max_price,
            cabin_class=cabin_class,
            preferred_airlines=preferred_airlines,
        )

        st.markdown(
            f"<div class='metric-container'><strong>{len(flight_results)} flights</strong> matching your route {origin or 'any origin'} → {destination or 'any destination'}.</div>",
            unsafe_allow_html=True,
        )

        if not flight_results:
            st.warning("No flights match your route and filters. Try removing a filter or broadening the search.")
        else:
            for flight in flight_results:
                st.markdown("<div class='flight-card'>", unsafe_allow_html=True)
                flight_cols = st.columns([2, 1])
                with flight_cols[0]:
                    st.markdown(f"### {flight['airline']} • {flight['flight']}")
                    st.markdown(f"**{flight['origin']} → {flight['destination']}**")
                    st.write(
                        f"Depart {flight['departure']} · Arrive {flight['arrival']} · {flight['duration']} · {flight['stops']}"
                    )
                    st.markdown(f"**Class:** {flight['class']}")
                with flight_cols[1]:
                    st.metric("Fare", f"${flight['price']}", delta=f"{st.session_state.travelers} pax")
                st.markdown(format_booking_markdown(flight["booking_links"]), unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")
st.caption("Designed for premium hotel and flight planning with multi-vendor booking options.")
