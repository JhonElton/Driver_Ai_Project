# Driver AI Monitoring & Verification System 
**Developed by: Elton Jhon Bantolino (BSIT - PUP)**

An end-to-end Data Science project for monitoring driver safety through telemetry analysis, sentiment classification of feedback, and OCR-based forgery detection.

## Features
- **Telemetry Analytics:** Predicts driver ratings based on speed and braking patterns.
- **NLP Feedback:** Automatically detects passenger sentiment and extracts key topics (e.g., phone usage, speeding).
- **Violation Detection:** Flags dangerous driving events using Machine Learning.
- **OCR Verification:** Scans and validates Driver's Licenses using Tesseract OCR.

## Project Structure
- `notebooks/`: Jupyter notebooks for data prep, EDA, and modeling.
- `data/`: Telemetry, feedback, and license image samples.
- `demos/`: Streamlit dashboard code.
- `src/`: Core Python scripts for forgery checking.

## Installation & Setup
1. **Clone the repo:**
   ```bash
   git clone [https://github.com/JohnElton/Driver_Ai_Project.git](https://github.com/JohnElton/Driver_Ai_Project.git)

## Initialize Virtual Environment
- python -m venv driver-ai-env
# To activate on Windows:
.\driver-ai-env\Scripts\activate
# To activate on Mac/Linux:
- source driver-ai-env/bin/activate

## Install Dependencies
- pip install -r requirements.txt

## Install Tesseract OCR:
- Download and install Tesseract for Windows from UB Mannheim.
- Ensure the path in streamlit_app.py matches your installation: pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

## Run the Dashboard
- streamlit run demos/streamlit_app.py