import streamlit as st
import requests

# App title and description
st.markdown("""
    <h1 style="text-align: center; font-size: 35px;">🍽️ SafeBite - Allergen Detection App</h1>
    <p style="text-align: center; font-size: 18px;">Welcome to <b>SafeBite</b>! 🌱 <br> 
    📋 Enter the Product Details & ensure you're Safe </p> 
""", unsafe_allow_html=True)

# Sidebar info
st.sidebar.title("ℹ️ About SafeBite")
st.sidebar.markdown("""
- **Project Name**: SafeBite  
- **Purpose**: Predict allergen content in food products  
- **Technology**: AI-powered with advanced encoding and modeling  
""")

# Custom CSS
st.markdown("""
<style>
    .stButton>button {
        font-size: 40px !important;
        font-weight: bold !important;
        height: 40px !important;
        width: 250px !important;
    }
</style>
""", unsafe_allow_html=True)

# Form for input
with st.form(key="product_form"):
    error_flag = False  

    col1, col2 = st.columns(2)

    with col1:
        food_product = st.text_input("🥘 Food Product", placeholder="Enter the food product name")
        if food_product.isnumeric():
            st.error("Food Product should not contain numbers.")
            error_flag = True

        main_ingredient = st.text_input("🌾 Main Ingredient", placeholder="Enter the main ingredient")
        if main_ingredient.isnumeric():
            st.error("Main Ingredient should not contain numbers.")
            error_flag = True

        sweetener = st.text_input("🍯 Sweetener", placeholder="Enter the sweetener used")
        if sweetener.isnumeric():
            st.error("Sweetener should not contain numbers.")
            error_flag = True

        fat_oil = st.text_input("🧈 Fat/Oil", placeholder="Enter the type of fat or oil used")
        if fat_oil.isnumeric():
            st.error("Fat/Oil should not contain numbers.")
            error_flag = True

    with col2:
        seasoning = st.text_input("🧂 Seasoning", placeholder="Enter the seasoning used")
        if seasoning.isnumeric():
            st.error("Seasoning should not contain numbers.")
            error_flag = True

        allergens = st.text_input("⚠️ Allergens", placeholder="List potential allergens (if any)")
        if allergens.isnumeric():
            st.error("Allergens should not contain numbers.")
            error_flag = True

        price = st.number_input("💲 Price ($)", min_value=0.0, step=0.1, format="%.2f")
        customer_rating = st.number_input("⭐ Customer Rating (Out of 5)", min_value=0.0, max_value=5.0, step=0.1)

    col1, col2, col3 = st.columns([1, 1.3, 1])
    with col2:
        submit_button = st.form_submit_button(label="🔍 Predict Allergens 🚀")

# On submit
if submit_button:
    if error_flag:
        st.warning("⚠️ Please resolve all errors before submission!")
    elif not all([food_product, main_ingredient, sweetener, fat_oil, seasoning, allergens]):
        st.warning("⚠️ Please fill in all fields! If a field doesn't apply, type 'None'.")
    else:
        user_input = {
            "Food Product": food_product,
            "Main Ingredient": main_ingredient,
            "Sweetener": sweetener,
            "Fat/Oil": fat_oil,
            "Seasoning": seasoning,
            "Allergens": allergens,
            "Price ($)": price,
            "Customer rating (Out of 5)": customer_rating
        }

        api_url = 'https://food-allergy-predictor.onrender.com'

        try:
            response = requests.post(api_url, json=user_input)
            result_json = response.json()

            if "error" in result_json:
                st.error(f"⚠️ API Error: {result_json['error']}")
            else:
                prediction = result_json["result"]

                # Show final result
                st.subheader("🔮 Prediction Result:")
                if "contains allergens" in prediction.lower():
                    st.error(f"🚨 {prediction}")
                else:
                    st.success(f"🎉 {prediction}")

        except Exception as e:
            st.error(f"Error during prediction: {e}")

# Footer
st.markdown("""
<hr>
<p style="text-align:center;">
    Built with ❤️ using Streamlit. <br>
    SafeBite® - Protecting you from hidden allergens! <br>
    Made by: <b>Sandeepkumar Yadav</b> <br>
    &copy;2024. All rights reserved.
</p>
""", unsafe_allow_html=True)
