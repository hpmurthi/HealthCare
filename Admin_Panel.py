import streamlit as st

def app():
    st.title("Admin Panel")
    st.markdown("""
    ### Admin Dashboard
    - **Users Registered**: 100
    - **Reports Processed**: 250
    - **Abusive Reports**: 0
    """)
    st.markdown("Manage users and reports here.")