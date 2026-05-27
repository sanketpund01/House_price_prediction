import streamlit as st
import joblib
import numpy as np

# 1. Load the trained model
model = joblib.load('house_model.pkl')

# 2. Set up the layout of your webpage
st.set_page_config(page_title="House Price Predictor", page_icon="🏠")
st.title("🏠 Indian House Price Prediction App")
st.write("Enter the exact specifications of the house below to estimate its market value in INR.")

st.markdown("---")
st.subheader("📋 House Specifications")

# Feature 1: Bedrooms (Slider matching your data range: 1 to 5)
bedrooms = st.slider("Number of Bedrooms", min_value=1, max_value=5, value=3, step=1)

# Feature 2: Square Footage (Number box matching your data range: 600 to 3000)
sqft = st.number_input("Square Footage (sq ft)", min_value=600, max_value=3000, value=1500, step=50)

# Feature 3: Age of the house (Slider matching your data range: 0 to 30 years)
age = st.slider("Age of the House (Years)", min_value=0, max_value=30, value=10, step=1)

# Feature 4: Location Tier (Dropdown matching your options: 1, 2, or 3)
location_tier = st.selectbox(
    "Location Tier (1 = Premium/Metropolitan, 2 = Semi-Urban, 3 = Rural/Basic)", 
    options=[1, 2, 3], 
    index=1
)

st.markdown("---")

# 4. Create a "Predict" button
if st.button("🔮 Calculate Estimated Price", use_container_width=True):
    # Group inputs in the EXACT order: [Bedrooms, Square Footage, Age (Years), Location Tier]
    features = np.array([[bedrooms, sqft, age, location_tier]])
    
    # Make the prediction
    prediction = model.predict(features)
    
    # Format the output as Indian Rupees (e.g., ₹1,50,00,000)
    predicted_price = float(prediction[0])
    
    # Display the result beautifully
    st.success(f"### 💰 Estimated House Price: ₹ {predicted_price:,.2f}")
