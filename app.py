import streamlit as st
import requests

st.title("AI Loan Approval System")

st.write("Enter applicant details")

income = st.number_input("Applicant Income", min_value=0)
co_income = st.number_input("Coapplicant Income", min_value=0)
age = st.number_input("Age", min_value=18, max_value=100)

employment = st.selectbox("Employment Status", ["Salaried", "Self-employed", "Contract", "Unemployed"])
marital = st.selectbox("Marital Status", ["Married", "Single"])
education = st.selectbox("Education Level", ["Graduate", "Not Graduate"])
gender = st.selectbox("Gender", ["Male", "Female"])
property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])
loan_purpose = st.selectbox("Loan Purpose", ["Home", "Car", "Education", "Business", "Personal"])
employer = st.selectbox("Employer Category", ["Private", "Government", "MNC", "Business", "Unemployed"])

dependents = st.number_input("Dependents", 0)
credit_score = st.number_input("Credit Score", 300, 900)
existing_loans = st.number_input("Existing Loans", 0)
dti = st.number_input("DTI Ratio", 0.0, 1.0)
savings = st.number_input("Savings", 0)
collateral = st.number_input("Collateral Value", 0)
loan_amount = st.number_input("Loan Amount", 0)
loan_term = st.number_input("Loan Term (months)", 1)

if st.button("Check Loan"):
    data = {
        "Applicant_Income": income,
        "Coapplicant_Income": co_income,
        "Employment_Status": employment,
        "Age": age,
        "Marital_Status": marital,
        "Dependents": dependents,
        "Credit_Score": credit_score,
        "Existing_Loans": existing_loans,
        "DTI_Ratio": dti,
        "Savings": savings,
        "Collateral_Value": collateral,
        "Loan_Amount": loan_amount,
        "Loan_Term": loan_term,
        "Loan_Purpose": loan_purpose,
        "Property_Area": property_area,
        "Education_Level": education,
        "Gender": gender,
        "Employer_Category": employer
    }

    response = requests.post("http://127.0.0.1:8000/predict", json=data)

    if response.status_code == 200:
        result = response.json()
        st.success(f"Loan Status: {result['Loan_Status']}")
        st.write(f"Confidence: {result['Confidence']}")
    else:
        st.error("Error connecting to AI backend")
