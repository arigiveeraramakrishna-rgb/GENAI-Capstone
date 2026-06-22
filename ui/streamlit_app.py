"""Streamlit UI for Loan Approval System.

This app connects to the FastAPI backend running on localhost:8001
Make sure the backend is running: uvicorn app.main:app --reload
"""

import streamlit as st
import requests
from datetime import datetime

st.set_page_config(page_title="Loan Approval System", layout="wide")

st.title("🏦 Agentic AI Intelligent Loan Approval System")
st.write("Submit loan application details to evaluate approval decision.")

# Check if backend is running
try:
    response = requests.get("http://127.0.0.1:8001/", timeout=2)
    if response.status_code == 200:
        st.success("✅ Backend API is connected")
except:
    st.warning("⚠️ Backend API not running! Start it with: `uvicorn app.main:app --reload`")

# Input form
age = st.number_input("Applicant Age", min_value=18, max_value=100, value=30)
income = st.number_input("Annual Income", min_value=0.0, value=1000000.0)
credit_score = st.number_input("Credit Score", min_value=300, max_value=900, value=720)
loan_amount = st.number_input("Loan Amount", min_value=0.0, value=500000.0)
tenure = st.number_input("Tenure (Months)", min_value=1, value=24)
liabilities = st.number_input("Existing Liabilities", min_value=0.0, value=5000.0)

employment_type = st.selectbox(
    "Employment Type",
    ["Full-time", "Contract", "Self-employed", "Unemployed"]
)

applicant_id = st.text_input(
    "Applicant ID",
    value="APP001"
)

location = st.text_input(
    "Location",
    value="Bengaluru"
)

application_timestamp = st.text_input(
    "Application Timestamp",
    value=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
)


if st.button("Evaluate Loan"):

    # payload = {
    #     "age": age,
    #     "income": income,
    #     "credit_score": credit_score,
    #     "loan_amount": loan_amount,
    #     "tenure": tenure,
    #     "liabilities": liabilities,
    #     "employment_type": employment_type
    # }
    payload = {
    "applicant_id": applicant_id,
    "age": age,
    "income": income,
    "employment_type": employment_type,
    "credit_score": credit_score,
    "loan_amount": loan_amount,
    "tenure": tenure,
    "liabilities": liabilities,
    "location": location,
    "application_timestamp": application_timestamp
}

    try:
        response = requests.post("http://127.0.0.1:8001/loan", json=payload)

        if response.status_code == 200:
            result = response.json()

            st.success("Loan evaluation completed successfully.")

            st.markdown("## Final Business Outcome")

            final_decision = result.get("final_decision", {})
            compliance_action = result.get("compliance_action", {})
            risk_analysis = result.get("risk_analysis", {})
            profile_analysis = result.get("profile_analysis", {})

            st.markdown(f"### Classification: {final_decision.get('classification', 'N/A')}")
            st.markdown(f"**Risk Score:** {final_decision.get('risk_score', 'N/A')}")
            st.markdown(f"**Confidence Level:** {final_decision.get('confidence_level', 'N/A')}")
            st.markdown(f"**LLM Used:** {final_decision.get('llm_used', False)}")

            st.markdown("### Explanation")
            st.write(final_decision.get("explanation", "No explanation available"))

            st.markdown("### Key Decision Factors")
            factors = final_decision.get("key_decision_factors", [])
            for factor in factors:
                st.write(f"- {factor}")

            st.markdown("### Compliance / Action")
            st.write(f"**Action Taken:** {compliance_action.get('action_taken', 'N/A')}")
            st.write(f"**Notification Sent:** {compliance_action.get('notification_sent', 'N/A')}")
            st.write(f"**Case ID:** {compliance_action.get('case_id', 'N/A')}")
            st.write(f"**Timestamp:** {compliance_action.get('timestamp', 'N/A')}")

            with st.expander("Profile Analysis Details"):
                st.json(profile_analysis)

            with st.expander("Risk Analysis Details"):
                st.json(risk_analysis)

            with st.expander("Raw Full Response"):
                st.json(result)

    except Exception as e:
        st.error(f"Error connecting to backend API: {e}")
        