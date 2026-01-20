"""
Streamlit App Entry Point for AI Travel Planner
Demo-ready, clean UI and comments for hackathon/presentation.
"""
import streamlit as st
from services.budget_engine import allocate_budget
from services.flight_service import get_cheapest_flights
from services.hotel_service import get_budget_hotels
from services.weather_service import get_weather_forecast

from services.llm_service import generate_itinerary
from services.smart_budget_replanner import smart_replan_budget
from services.destination_planner import plan_destination
from services.nearby_destination_recommender import recommend_nearby_destinations

from services.local_food_budget_ai import suggest_local_food
from services.destination_helper import suggest_destinations


# --- App Title ---
st.title("🧳 AI Travel Planner")
st.caption("Budget-aware, AI-powered trip planning for everyone!")



# --- User Input Form ---
st.header("1️⃣ Enter Your Trip Details")
source = st.text_input("Source City")
destination = st.text_input("Destination City")
dates = st.date_input("Travel Dates", [])
tourism_type = st.selectbox("Tourism Type", ["solo", "friends", "family"])
interests = st.text_input("Interests (optional)")

# --- Destination Planner Helper ---
if not destination:
    st.info("Not sure where to go? Get suggestions based on your travel type!")
    if st.button("Suggest Destinations"):
        suggestions = suggest_destinations(tourism_type, interests)
        for s in suggestions:
            st.write(f"{s['city']}: {s['desc']}")

budget = st.number_input("Total Budget (₹)", min_value=100, step=50)


# --- Main Action Button ---
if st.button("🚀 Plan My Trip"):
    if not (source and destination and dates and budget and tourism_type):
        st.error("Please fill all required fields.")
    else:

        # --- Budget allocation ---
        st.header("2️⃣ Budget Breakdown")
        budget_breakdown = allocate_budget(budget, tourism_type)
        st.json(budget_breakdown)

        # --- Smart Budget Re-Planner ---
        st.header("💡 Smart Budget Re-Planner (Very Impressive)")
        user_priority = st.selectbox("If you want to prioritize, pick one:", ["travel", "stay", "activities"], key="priority")
        if st.button("Replan Budget", key="replan"):
            new_budget = smart_replan_budget(budget_breakdown.copy(), user_priority)
            st.success(f"New Budget Allocation: {new_budget}")


        # --- Flight suggestions ---
        st.header("3️⃣ Flight Suggestions")
        flights = get_cheapest_flights(source, destination, dates, budget_breakdown['travel'])
        if flights:
            for f in flights:
                st.success(f"✈️ {f['airline']} | ₹{f['cost']} | {f['departure']} → {f['arrival']} ({f['duration']})")
        else:
            st.warning("No flights found within budget.")

        # --- Destination Planner ---
        st.header("🌍 Destination Planner")
        activities = plan_destination(destination, interests)
        for a in activities:
            st.info(f"{a['name']} ({a['type']}): {a['desc']}")

        # --- Nearby Destination Recommender ---
        st.header("🚗 Nearby Destination Recommender (Huge WOW)")
        nearby = recommend_nearby_destinations(destination)
        for n in nearby:
            st.write(f"{n['city']} ({n['distance_km']} km): {n['desc']}")


        # --- Hotel suggestions ---
        st.header("4️⃣ Hotel Suggestions")
        hotels = get_budget_hotels(destination, dates, budget_breakdown['stay'], tourism_type)
        if hotels:
            for h in hotels:
                st.info(f"🏨 {h['name']} | ₹{h['price_per_night']}/night | {h['rating']}★ | {h['nights']} nights")
        else:
            st.warning("No hotels found within budget.")

        # --- Local Food Budget AI ---
        st.header("🍜 Local Food Budget AI")
        food = suggest_local_food(destination, budget_breakdown['activities'], len(dates))
        st.write(f"Daily Food Budget: ₹{food['daily_budget']}")
        for f in food['suggestions']:
            st.write(f"{f['name']} (₹{f['cost']}): {f['desc']}")

        # --- Weather forecast ---
        st.header("5️⃣ Weather Forecast")
        weather = get_weather_forecast(destination, dates)
        for w in weather:
            st.write(f"{w['date']}: {w['forecast']} (High: {w['high']}°C, Low: {w['low']}°C)")

        # --- AI Itinerary ---
        st.header("6️⃣ Day-wise Itinerary")
        user_input = {
            'source': source,
            'destination': destination,
            'dates': dates,
            'budget': budget,
            'tourism_type': tourism_type,
            'interests': interests
        }
        itinerary = generate_itinerary(user_input, budget_breakdown, flights, hotels, weather)
        for day, plan in itinerary.items():
            st.markdown(f"**{day}**")
            st.write(plan)
