import streamlit as st

def app():
    st.title("User Dashboard")
    st.markdown("Welcome to your dashboard!")
    
    st.subheader("📂 Upload Report")
    st.file_uploader("Upload a medical report (PDF, image, or text)", type=["pdf", "txt", "png", "jpg", "jpeg", "docx"])
    
    st.subheader("📊 Past Reports")
    st.markdown("No reports uploaded yet.")  # Replace with dynamic content
    
    st.subheader("🔔 Health Alerts")
    st.markdown("No alerts at the moment.")  # Replace with dynamic content
    
    st.subheader("📢 Doctor Connect (Coming Soon)")
    st.markdown("Connect with healthcare professionals directly from the app.")