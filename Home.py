import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Multiple Disease Prediction System",
    page_icon="🏥",
    layout="wide"
)

# Title and Introduction
st.title("🏥 Multiple Disease Prediction System")
st.markdown("---")

# Overview
st.write("""
### Welcome to the AI-Powered Health Assistant
This system utilizes Machine Learning models to predict the likelihood of various diseases based on medical parameters. 
Please select a module from the **sidebar** to proceed.

#### Available Modules:
- **🧬 Diabetes Prediction:** Estimates risk based on glucose, insulin, and BMI.
- **❤️ Heart Disease Prediction:** Analyzes cardiovascular health metrics.
- **🧠 Parkinson's Prediction:** Detects patterns in vocal frequencies.
- **💊 Typhoid Prediction:** Assesses symptoms like fever and abdominal pain.
""")

# Sidebar Info
st.sidebar.success("Select a disease model above.")
st.sidebar.info("Disclaimer: This AI tool is for informational purposes only and does not replace professional medical diagnosis.")