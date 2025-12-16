import streamlit as st

# Page title
st.title("Personal Profile Card")

# Sidebar contact info
st.sidebar.header("Contact Information")
st.sidebar.write("📧 Email: arun@example.com")
st.sidebar.write("📞 Phone: +91 9876543210")
st.sidebar.write("🌐 LinkedIn: linkedin.com/in/arun")

# Create two columns
col1, col2 = st.columns([1, 2])

# Left column - Photo
with col1:
    st.image("cloud.png", width=200, caption="Profile Photo")

# Right column - Details
with col2:
    st.subheader("Arun Kumar")
    st.write("""
    I am a passionate learner interested in Python, 
    Data Science, and Machine Learning.
    
    I enjoy building projects using Streamlit 
    and working on real-world applications.
    """)
