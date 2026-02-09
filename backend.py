from fastapi import FastAPI
import pandas as pd
import joblib
import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

# -----------------------------
# Load environment variables
# -----------------------------
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

# -----------------------------
# Load model
# -----------------------------
model = joblib.load("loan_model.pkl")

# -----------------------------
# Create DB engine
# -----------------------------
engine = create_engine(DATABASE_URL)

# -----------------------------
# FastAPI app
# -----------------------------
app = FastAPI()


# -----------------------------
# Create table on startup
# -----------------------------
@app.on_event("startup")
def startup():
    print("Creating table if not exists...")
    with engine.begin() as conn:
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS predictions (
                id SERIAL PRIMARY KEY,
                applicant_income FLOAT,
                coapplicant_income FLOAT,
                loan_amount FLOAT,
                loan_term FLOAT,
                credit_score FLOAT,
                dti FLOAT,
                age FLOAT,
                savings FLOAT,
                collateral_value FLOAT,
                dependents FLOAT,
                existing_loans FLOAT,
                employment_status VARCHAR(50),
                marital_status VARCHAR(50),
                loan_purpose VARCHAR(50),
                property_area VARCHAR(50),
                education_level VARCHAR(50),
                gender VARCHAR(50),
                employer_category VARCHAR(50),
                prediction VARCHAR(10),
                approval_probability FLOAT
            );
        """))
    print("Startup complete.")


# -----------------------------
# Home route
# -----------------------------
@app.get("/")
def home():
    return {"message": "Loan API Running"}


# -----------------------------
# Prediction route
# -----------------------------
@app.post("/predict")
def predict(data: dict):
    print("Prediction request received")

    df = pd.DataFrame([data])

    prediction = model.predict(df)[0]
    probability = float(model.predict_proba(df)[0][1])

    with engine.begin() as conn:
        conn.execute(text("""
            INSERT INTO predictions (
                applicant_income,
                coapplicant_income,
                loan_amount,
                loan_term,
                credit_score,
                dti,
                age,
                savings,
                collateral_value,
                dependents,
                existing_loans,
                employment_status,
                marital_status,
                loan_purpose,
                property_area,
                education_level,
                gender,
                employer_category,
                prediction,
                approval_probability
            )
            VALUES (
                :ai, :ci, :la, :lt, :cs, :dti, :age, :sav, :col,
                :dep, :ex, :emp, :mar, :pur, :prop, :edu,
                :gen, :empcat, :pred, :prob
            )
        """), {
            "ai": data["Applicant_Income"],
            "ci": data["Coapplicant_Income"],
            "la": data["Loan_Amount"],
            "lt": data["Loan_Term"],
            "cs": data["Credit_Score"],
            "dti": data["DTI_Ratio"],
            "age": data["Age"],
            "sav": data["Savings"],
            "col": data["Collateral_Value"],
            "dep": data["Dependents"],
            "ex": data["Existing_Loans"],
            "emp": data["Employment_Status"],
            "mar": data["Marital_Status"],
            "pur": data["Loan_Purpose"],
            "prop": data["Property_Area"],
            "edu": data["Education_Level"],
            "gen": data["Gender"],
            "empcat": data["Employer_Category"],
            "pred": prediction,
            "prob": probability
        })

    print("Inserted into DB")

    return {
        "prediction": prediction,
        "approval_probability": probability
    }
