import streamlit as st
import json
from backend.carbon_calculator import calculate_carbon
from backend.pollinator_advisor import get_companion_and_pollinators

st.set_page_config(page_title="EcoFarm Advisor", layout="wide")

st.title("🌾 EcoFarm Advisor")
st.markdown("Helping farmers reduce 🌍 carbon footprint & boost 🌸 pollination for better yields.")

menu = ["Carbon Footprint Calculator", "Pollinator & Companion Advisor", "Eco Report"]
choice = st.sidebar.radio("Choose a tool:", menu)

# Store results in session
if "carbon_result" not in st.session_state:
    st.session_state.carbon_result = None
if "pollinator_result" not in st.session_state:
    st.session_state.pollinator_result = None

if choice == "Carbon Footprint Calculator":
    st.header("🌍 Carbon Footprint Calculator")
    land_size = st.number_input("Land size (hectares)", min_value=0.5, step=0.5)
    fertilizer = st.number_input("Fertilizer used (kg)", min_value=0, step=10)
    machinery_hours = st.number_input("Machinery usage (hours)", min_value=0, step=1)
    irrigation = st.number_input("Irrigation (litres)", min_value=0, step=100)

    if st.button("Calculate Carbon"):
        result = calculate_carbon(land_size, fertilizer, machinery_hours, irrigation)
        st.success(f"Your estimated footprint: **{result:.2f} tons CO₂e per hectare** 🌍")
        st.session_state.carbon_result = result

elif choice == "Pollinator & Companion Advisor":
    st.header("🌿 Pollinator & Companion Plant Advisor")
    with open("data/crop_pollinator_data.json", "r") as f:
        crop_data = json.load(f)

    crop = st.selectbox("Select your main crop:", list(crop_data.keys()))

    if st.button("Get Suggestions"):
        companions, pollinators = get_companion_and_pollinators(crop)
        st.success(f"✅ For **{crop}**:")
        st.write("**Companion plants:** ", ", ".join(companions))
        st.write("**Pollinator-friendly plants:** ", ", ".join(pollinators))
        st.session_state.pollinator_result = {"crop": crop, "companions": companions, "pollinators": pollinators}

elif choice == "Eco Report":
    st.header("📊 EcoFarm Report")
    if st.session_state.carbon_result and st.session_state.pollinator_result:
        st.subheader("Your Farm Summary")
        st.write(f"🌍 Carbon Footprint: **{st.session_state.carbon_result:.2f} tons CO₂e/ha**")
        st.write(f"🌿 Crop: **{st.session_state.pollinator_result['crop']}**")
        st.write("👩‍🌾 Companion Plants: ", ", ".join(st.session_state.pollinator_result['companions']))
        st.write("🐝 Pollinator Plants: ", ", ".join(st.session_state.pollinator_result['pollinators']))

        # Simple eco score
        eco_score = max(100 - int(st.session_state.carbon_result * 5), 10)
        st.metric("🌟 Eco Score", f"{eco_score}/100")

    else:
        st.warning("Please run both calculators first!")
