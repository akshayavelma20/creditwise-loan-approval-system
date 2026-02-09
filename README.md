# CreditWise – AI Loan Approval System

An end-to-end machine learning system that predicts loan approval in real time.

## 🚀 Features
- ML pipeline with preprocessing & encoding
- Logistic Regression model
- FastAPI backend for inference
- Streamlit user interface
- PostgreSQL database to store predictions
- Environment-based configuration for security

## 🧠 Architecture
User → Streamlit → FastAPI → ML Model → PostgreSQL

## 🛠 Tech Stack
Python, Scikit-learn, FastAPI, Streamlit, PostgreSQL, SQLAlchemy

## ▶ Run Backend
uvicorn backend:app --reload

## ▶ Run Frontend
streamlit run app.py

## 🎯 Outcome
Users can input applicant data, receive approval prediction with probability, and results are stored for tracking & analytics.
