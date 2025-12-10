import streamlit as st

st.title("AI Credit Scoring System (School Project)")

st.write("Welcome! Enter the details below to get a credit score.")

# Input fields
income = st.number_input("Monthly Income", min_value=0)
expenses = st.number_input("Monthly Expenses", min_value=0)
savings = st.number_input("Savings Amount", min_value=0)
repayment_history = st.slider("Repayment History (0 = poor, 100 = excellent)", 0, 100)

# Simple formula
score = (0.3 * income) - (0.2 * expenses) + (0.2 * savings) + (0.3 * repayment_history)

if st.button("Calculate Credit Score"):
    st.subheader(f"Your Credit Score: {round(score, 2)}")

    if score < 40:
        st.error("Risk Level: HIGH")
    elif score < 70:
        st.warning("Risk Level: MEDIUM")
    else:
        st.success("Risk Level: LOW")
