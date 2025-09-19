# AI-Powered Medical Report Simplifier

An AI tool that simplifies medical test reports (PDF or text) into patient-friendly explanations, e.g., "Your hemoglobin is low => possible anemia."

## SDG Alignment
- SDG 3: Good Health and Well-being
- SDG 10: Reduced Inequalities

## Features
- Upload PDF or TXT medical reports
- AI-powered simplification using Hugging Face models
- Simple, understandable output

## Prerequisites
- Python 3.8 or higher
- Pip (Python package installer)

## Setup
1. Download or clone this repository.
2. Navigate to the project directory.
3. Install dependencies: `pip install -r requirements.txt`
4. Run the app: `streamlit run app.py`

## Usage
1. Open the app in your browser at http://localhost:8501 after running `streamlit run app.py`.
2. Upload a medical report file (PDF or TXT).
3. View the extracted text and the AI-generated simplified explanation.

## Demo
- Upload the sample report from `data/sample_report.txt` to see an example.
- The app will display the original text and a patient-friendly summary, e.g., highlighting low hemoglobin as possible anemia.
- [Add screenshots or GIF here]

## Technologies
- Streamlit for UI
- Hugging Face Transformers for AI
- PyPDF2 for PDF parsing

## License
Open source. See LICENSE for details.

## Contributing
Feel free to contribute improvements!
