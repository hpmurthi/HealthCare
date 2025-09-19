import streamlit as st
from pages import Home, Login, Register, Dashboard, About_Us, Contact_Us, Admin_Panel
from utils import parse_pdf, parse_txt, preprocess_text, parse_image
from models.summarizer import simplify_report
from deep_translator import GoogleTranslator
from gtts import gTTS
import os
import tempfile
import logging
from io import BytesIO

# Set up logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

# App title and description
st.set_page_config(page_title="AI Medical Report Simplifier", layout="wide")
st.title("AI-Powered Medical Report Simplifier")
st.markdown("""
Upload a medical report (PDF, TXT, image, or DOCX) and get a simplified, patient-friendly explanation.
""")

# File uploader
uploaded_file = st.file_uploader("Choose a file", type=["pdf", "txt", "png", "jpg", "jpeg", "docx"], key="main_app_file_uploader")

# Language selection
language_option = st.selectbox("Select output language", ["English", "Kannada", "Hindi"])

# Process uploaded file
if uploaded_file is not None:
    st.success("File uploaded successfully!")
    st.write("File name:", uploaded_file.name)

    # Process the file
    try:
        if uploaded_file.type == "application/pdf":
            text = parse_pdf(uploaded_file)
        elif uploaded_file.type in ["image/png", "image/jpeg", "image/jpg"]:
            text = parse_image(uploaded_file)
        elif uploaded_file.type == "text/plain":
            text = parse_txt(uploaded_file)
        elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
            import docx
            doc = docx.Document(uploaded_file)
            text = "\n".join([para.text for para in doc.paragraphs])
        else:
            st.error("Unsupported file type. Please upload a PDF, TXT, image, or DOCX file.")
            text = ""
    except Exception as e:
        st.error(f"Error processing file: {str(e)}")
        logging.error(f"Error processing file: {str(e)}")
        text = ""

    if text:
        text = preprocess_text(text)

        st.subheader("Extracted Text:")
        st.text_area("Report Text", text, height=200)

        # Simplify
        with st.spinner("Generating simplified explanation..."):
            simplified = simplify_report(text)

        # Summarization confidence score (mocked for now)
        confidence_score = 95  # Example: Replace with actual confidence calculation if available
        st.markdown(f"**Summarization Confidence Score:** {confidence_score}%")

        # Translate if needed
        if language_option != "English":
            try:
                translated = GoogleTranslator(source='auto', target=language_option.lower()).translate(simplified)
            except Exception as e:
                translated = f"Translation error: {str(e)}"
                logging.error(f"Translation error: {str(e)}")
        else:
            translated = simplified

        st.subheader(f"Simplified Explanation ({language_option}):")

        # Highlight problems and solutions
        lines = translated.split('\n')
        for line in lines:
            if "low" in line.lower() or "high" in line.lower() or "abnormal" in line.lower():
                st.markdown(f"<h2 style='color:red;'>{line}</h2>", unsafe_allow_html=True)
            elif "possible" in line.lower() or "may" in line.lower() or "suggests" in line.lower():
                st.markdown(f"<h3 style='color:orange;'>{line}</h3>", unsafe_allow_html=True)
            else:
                st.markdown(f"<p>{line}</p>", unsafe_allow_html=True)

        # Text to speech
        if st.button("🔊 Listen to Explanation"):
            try:
                tts = gTTS(text=translated, lang='en' if language_option == "English" else 'kn' if language_option == "Kannada" else 'hi')
                with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
                    tts.save(fp.name)
                    audio_file_path = fp.name  # Save the file path for later use

                # Open and play the audio file
                with open(audio_file_path, "rb") as audio_file:
                    audio_bytes = audio_file.read()
                    st.audio(audio_bytes, format="audio/mp3")

                # Delete the temporary file after it is closed
                os.remove(audio_file_path)
            except Exception as e:
                st.error(f"Error in text-to-speech: {str(e)}")
                logging.error(f"Error in text-to-speech: {str(e)}")

        # Download explanation
        st.download_button(
            label="📥 Download Explanation",
            data=translated,
            file_name="simplified_explanation.txt",
            mime="text/plain",
        )
    else:
        st.warning("No text extracted from the file. Please ensure it's a valid medical report.")
else:
    st.info("Please upload a file to get started.")

# Sidebar navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Home", "Login", "Register", "Dashboard", "About Us", "Contact Us", "Admin Panel"])

# Load the selected page
if page == "Home":
    Home.app()
elif page == "Login":
    Login.app()
elif page == "Register":
    Register.app()
elif page == "Dashboard":
    Dashboard.app()
elif page == "About Us":
    About_Us.app()
elif page == "Contact Us":
    Contact_Us.app()
elif page == "Admin Panel":
    Admin_Panel.app()