import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="House Price Predictor", page_icon="🏠")

@st.cache_resource
def load_model():
    return joblib.load("house_price_model.pkl")

@st.cache_data
def load_lookup():
    return pd.read_csv("location_lookup.csv")

model, lookup = load_model(), load_lookup()

def fmt(p):
    return f"PKR {p / 1e7:.2f} Crore" if p >= 1e7 else f"PKR {p / 1e5:.1f} Lakh"

st.title("🏠 Pakistan House Price Predictor")
st.write("Enter the property details and click Predict.")

city = st.selectbox("City", sorted(lookup["city"].unique()))
locs = lookup[lookup["city"] == city]
location = st.selectbox("Location", sorted(locs["location"]))
ptype = st.selectbox("Property type", ["House", "Flat", "Upper Portion", "Lower Portion", "Room", "Farm House", "Penthouse"])

c1, c2, c3 = st.columns(3)
area = c1.number_input("Area (Marla)", 1.0, 25.0, 5.0, 0.5, help="1 Kanal = 20 Marla")
bedrooms = c2.number_input("Bedrooms", 0, 10, 3)
baths = c3.number_input("Baths", 0, 10, 3)

if st.button("Predict Price"):
    row = locs[locs["location"] == location].iloc[0]
    X = pd.DataFrame([{"property_type": ptype, "location": location, "city": city,
                       "latitude": row["latitude"], "longitude": row["longitude"],
                       "baths": baths, "bedrooms": bedrooms, "area_marla": area,
                       "year_added": 2019, "total_rooms": bedrooms + baths}])
    price = model.predict(X)[0]
    st.success(f"Estimated price: {fmt(price)}")
    MAE = 3191674.978
    st.info(f"Likely range: {fmt(max(price - MAE, 0))} to {fmt(price + MAE)} (based on the model's average error)")
    st.write(f"**Price per Marla:** {fmt(price / area)}")
    st.write(f"**Property:** {area} Marla {ptype} in {location}, {city}")
    st.caption("This is an estimate from a machine learning model trained on Zameen.com listings.")