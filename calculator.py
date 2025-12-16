import streamlit as st

# --------------------------------------------------
# 1. App Title
# --------------------------------------------------
st.title("🏠 Home Loan EMI Calculator")

# --------------------------------------------------
# 2. User Inputs
# --------------------------------------------------

# Loan amount input
loan_amount = st.number_input(
    "Loan Amount (₹)",
    min_value=0.0,
    step=1000.0
)

# Loan duration input (years)
years = st.number_input(
    "Loan Duration (Years)",
    min_value=1,
    step=1
)

# Annual interest rate input
interest_rate = st.number_input(
    "Annual Interest Rate (%)",
    min_value=0.0,
    step=0.1
)

# --------------------------------------------------
# 3. EMI Calculation
# --------------------------------------------------
if st.button("Calculate EMI"):

    # Convert annual rate to monthly rate
    monthly_interest_rate = interest_rate / (12 * 100)

    # Total number of monthly payments
    number_of_payments = years * 12

    # EMI formula
    emi = (
        loan_amount
        * monthly_interest_rate
        * (1 + monthly_interest_rate) ** number_of_payments
    ) / (
        (1 + monthly_interest_rate) ** number_of_payments - 1
    )

    # Display result
    st.success(f"Monthly EMI: ₹ {emi:.2f}")

# --------------------------------------------------
# 4. EMI Formula Explanation
# --------------------------------------------------
st.markdown("---")
st.subheader("📘 EMI Calculation Formula")

st.write("""
**EMI (Equated Monthly Installment)** is calculated using the formula:

EMI = (P × r × (1 + r)<sup>n</sup>) / ((1 + r)<sup>n</sup> − 1)

**Where:**
- **P** = Principal loan amount  
- **r** = Monthly interest rate (Annual rate ÷ 12 ÷ 100)  
- **n** = Total number of monthly payments (Years × 12)
""", unsafe_allow_html=True)
