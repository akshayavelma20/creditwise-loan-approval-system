from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib
import mysql.connector
from datetime import datetime

app = FastAPI()

model = joblib.load("loan_model.pkl")

class LoanRequest(BaseModel):
    Applicant_Income: float
    Coapplicant_Income: float
    Age: int
    Employment_Status: str
    Marital_Status: str
    Education_Level: str
    Gender: str
    Property_Area: str
    Loan_Purpose: str
    Employer_Category: str
    Dependents: int
    Credit_Score: int
    Existing_Loans: int
    DTI_Ratio: float
    Savings: float
    Collateral_Value: float
    Loan_Amount: float
    Loan_Term: int

@app.post("/predict")
def predict(data: LoanRequest):

    df = pd.DataFrame([data.dict()])
    df["Applicant_ID"] = 0
    df = df[model.feature_names_in_]

    proba = model.predict_proba(df)[0][1]
    status = "Approved" if proba >= 0.5 else "Rejected"

    # OPEN DB connection inside request
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Akshaya@20",
        database="loan_ai"
    )
    cursor = db.cursor()

    cursor.execute(
        """
        INSERT INTO loan_applications
        (applicant_income, credit_score, loan_amount, employment_status, loan_status, confidence, created_at)
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        """,
        (
            data.Applicant_Income,
            data.Credit_Score,
            data.Loan_Amount,
            data.Employment_Status,
            status,
            float(proba),
            datetime.now()
        )
    )

    db.commit()
    cursor.close()
    db.close()

    return {
        "Loan_Status": status,
        "Confidence": round(float(proba), 2)
    }
