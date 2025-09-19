import streamlit as st
from models.summarizer import simplify_report

def app():
    st.title("AI-Powered Medical Report Simplifier")
    st.markdown("""
    Upload a medical report (PDF, TXT, image, or DOCX) and get a simplified, patient-friendly explanation.
    """)

    uploaded_file = st.file_uploader("Choose a file", type=["pdf", "txt", "png", "jpg", "jpeg", "docx"], key="ai_report_file_uploader")
    language_option = st.selectbox("Select output language", ["English", "Kannada", "Hindi"])

    if uploaded_file is not None:
        st.success("File uploaded successfully!")
        st.write("File name:", uploaded_file.name)
        text = uploaded_file.read().decode("utf-8")  # Replace with actual text extraction logic

        with st.spinner("Generating summaries..."):
            short_summary = simplify_report(text)  # Placeholder for short summary
            detailed_summary = simplify_report(text)  # Placeholder for detailed summary
            bullet_summary = simplify_report(text)  # Placeholder for bullet points
            patient_friendly = simplify_report(text)  # Placeholder for patient-friendly summary

        st.subheader("Short Summary:")
        st.text_area("Short", short_summary, height=100)

        st.subheader("Detailed Summary:")
        st.text_area("Detailed", detailed_summary, height=200)

        st.subheader("Bullet Points:")
        st.text_area("Bullets", bullet_summary, height=150)

        st.subheader("Patient-Friendly Explanation:")
        st.text_area("Patient-Friendly", patient_friendly, height=200)

        st.download_button(
            label="📥 Download All Summaries",
            data=f"Short Summary:\n{short_summary}\n\nDetailed Summary:\n{detailed_summary}\n\nBullet Points:\n{bullet_summary}\n\nPatient-Friendly Explanation:\n{patient_friendly}",
            file_name="all_summaries.txt",
            mime="text/plain",
        )
    else:
        st.info("Please upload a file to get started.")
