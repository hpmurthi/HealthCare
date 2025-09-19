import streamlit as st
def app():
    st.title("Login")
    st.markdown("Please log in to access your dashboard.")
    email = st.text_input("Email or Phone")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        from utils.mongodb import find_user_by_email
        user = find_user_by_email(email)
        if user and user.get("password") == password:
            st.success("Logged in successfully!")
        else:
            st.error("Invalid email/phone or password.")
    