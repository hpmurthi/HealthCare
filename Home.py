import streamlit as st

def app():
    st.title("Welcome to AI Medical Report Simplifier")
    st.markdown("""
    ### Understand Your Medical Reports Easily with AI
    This tool simplifies complex medical reports into patient-friendly explanations.

    #### Features:
    - Upload medical reports in PDF, TXT, image, or DOCX formats.
    - Get simplified, patient-friendly summaries.
    - Translate summaries into multiple languages.
    - Listen to the explanation with text-to-speech.
    - Download the simplified explanation.

    #### Get Started:
    - Use the navigation menu on the left to explore the app.
    - [Login](#) or [Register](#) to access your dashboard.
    """)
    st.image("https://via.placeholder.com/800x400.png?text=Healthcare+AI+Simplifier", use_column_width=True)

def app():
    st.title("Register")
    st.markdown("Create an account to get started.")
    name = st.text_input("Name")
    age = st.number_input("Age", min_value=0, max_value=120, step=1)
    gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    email = st.text_input("Email or Phone")
    password = st.text_input("Password", type="password")
    if st.button("Register"):
        from utils.mongodb import insert_user, find_user_by_email
        if find_user_by_email(email):
            st.error("User already exists with this email/phone.")
        else:
            user_data = {"name": name, "age": age, "gender": gender, "email": email, "password": password}
            insert_user(user_data)
            st.success("Account created successfully!")