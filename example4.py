#Showing tables and chartsw
import streamlit as st
import pandas as pd


# Create DataFrame
data = pd.DataFrame(
    {
        "day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
        "sales": [10, 20, 15, 25, 30, 18, 22]
    }
)

# Display table
st.subheader("Sales Table")
st.dataframe(data)

# Line chart
st.subheader("Sales Line Chart")
st.line_chart(data.set_index("day"))

# Bar chart
st.subheader("Sales Bar Chart")
st.bar_chart(data.set_index("day"))
