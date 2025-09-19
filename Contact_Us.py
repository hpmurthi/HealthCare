import streamlit as st

def app():
    st.title("Contact Us")
    st.markdown("""
    ### We'd love to hear from you!
    If you have any questions, feedback, or suggestions, feel free to reach out.

    - **Email**: plhaharipriya952@gmail.com
    - **Phone**: +91 8088565324
    - **Address**: 123 HealthTech Lane, Innovation City, USA

    """)
    st.text_area("Message", placeholder="Write your message here...")
    if st.button("Send"):
        st.success("Message sent successfully!")