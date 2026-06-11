import streamlit as st
import joblib
import numpy as np
import pandas as pd


pipeline = joblib.load('model.pkl')

st.title("🏠 Real Estate Price Intelligence")
st.write("Enter house details to predict the price!")

st.header("House Details")

grlivarea = st.number_input("Living Area (sq ft)", min_value=500, max_value=6000, value=1500)
overallqual = st.slider("Overall Quality (1-10)", min_value=1, max_value=10, value=5)
exterqual = st.selectbox("Exterior Quality", ['Ex', 'Gd', 'TA', 'Fa'])
bsmtcond = st.selectbox("Basement Condition", ['Gd', 'TA', 'Fa', 'Po'])

if st.button("Predict Price 💵"):

   
    input_data = {
        'GrLivArea': grlivarea,
        'OverallQual': overallqual,
        'ExterQual_Ex': 1 if exterqual == 'Ex' else 0,
        'ExterQual_Fa': 1 if exterqual == 'Fa' else 0,
        'ExterQual_Gd': 1 if exterqual == 'Gd' else 0,
        'ExterQual_TA': 1 if exterqual == 'TA' else 0,
        'BsmtCond_Fa': 1 if bsmtcond == 'Fa' else 0,
        'BsmtCond_Gd': 1 if bsmtcond == 'Gd' else 0,
        'BsmtCond_Po': 1 if bsmtcond == 'Po' else 0,
        'BsmtCond_TA': 1 if bsmtcond == 'TA' else 0,
    }

    input_df = pd.DataFrame([input_data])

    prediction = pipeline.predict(input_df)
    actual_price = np.expm1(prediction[0])

    st.success(f"💰 Predicted Price: ${actual_price:,.0f}")