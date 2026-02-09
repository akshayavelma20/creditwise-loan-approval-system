import streamlit as st
import requests

st.title("Loan Approval System")

applicant_income = st.number_input("Applicant Income", min_value=0)
coapplicant_income = st.number_input("Coapplicant Income", min_value=0)
loan_amount = st.number_input("Loan Amount", min_value=0)
loan_term = st.number_input("Loan Term", min_value=0)
credit_score = st.number_input("Credit Score", min_value=0)
dti = st.number_input("DTI Ratio", format="%.2f")
age = st.number_input("Age", min_value=18)
savings = st.number_input("Savings", min_value=0)
collateral_value = st.number_input("Collateral Value", min_value=0)
dependents = st.number_input("Dependents", min_value=0)
existing_loans = st.number_input("Existing Loans", min_value=0)

employment_status = st.selectbox(
    "Employment Status", ["Salaried", "Self-employed", "Unemployed", "Contract"]
)
marital_status = st.selectbox("Marital Status", ["Single", "Married"])
loan_purpose = st.selectbox(
    "Loan Purpose", ["Home", "Car", "Education", "Personal", "Business"]
)
property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])
education = st.selectbox("Education Level", ["Graduate", "Not Graduate"])
gender = st.selectbox("Gender", ["Male", "Female"])
employer_category = st.selectbox(
    "Employer Category", ["Private", "Government", "MNC", "Business", "Unemployed"]
)

if st.button("Predict"):

    payload = {
        "Applicant_Income": applicant_income,
        "Coapplicant_Income": coapplicant_income,
        "Loan_Amount": loan_amount,
        "Loan_Term": loan_term,
        "Credit_Score": credit_score,
        "DTI_Ratio": dti,
        "Age": age,
        "Savings": savings,
        "Collateral_Value": collateral_value,
        "Dependents": dependents,
        "Existing_Loans": existing_loans,
        "Employment_Status": employment_status,
        "Marital_Status": marital_status,
        "Loan_Purpose": loan_purpose,
        "Property_Area": property_area,
        "Education_Level": education,
        "Gender": gender,
        "Employer_Category": employer_category,
    }

    response = requests.post("http://127.0.0.1:8000/predict", json=payload)

    if response.status_code == 200:
        result = response.json()
        st.success(f"Prediction: {result['prediction']}")
        st.write(f"Approval Probability: {round(result['approval_probability'] * 100, 2)}%")
    else:
        st.error("API Error")
