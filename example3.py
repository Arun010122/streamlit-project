import streamlit as st

# 1. Text display
st.title("Core Widgets Demo")

st.markdown("**Bold text**, *italics*, and `code` style.")
st.write("This is a simple paragraph rendered by Streamlit.")

# 2. Core input widgets
name = st.text_input("Enter your name")

age = st.number_input(
    "Enter your age",
    min_value=0,
    max_value=120,
    step=1
)

hobby = st.selectbox(
    "Select a hobby",
    ["Reading", "Sports", "Music", "Coding"]
)

rating = st.slider(
    "How confident are you in Python?",
    0,
    10,
    5
)

# 3. Button action
if st.button("Submit"):
    st.success(
        f"Name: {name}, Age: {age}, Hobby: {hobby}, Confidence: {rating}/10"
    )
