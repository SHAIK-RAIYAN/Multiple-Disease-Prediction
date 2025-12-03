import os
import pickle
import streamlit as st

# Load the saved model

st.set_page_config(page_title="Diabetes Prediction", layout="wide", page_icon="")

working_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(working_dir)

# Load the saved model
model_path = os.path.join(parent_dir, 'models', 'diabete_model.sav')
diabetes_model = pickle.load(open(model_path, 'rb'))

# Hide Streamlit UI elements and add Back to Home button
hide_ui_css = '''
<style>
    /* Hide Sidebar */
    [data-testid="stSidebar"] {
        display: none;
    }
    
    /* Hide Header */
    header {
        visibility: hidden;
    }
    
    /* Hide Deploy button and hamburger menu */
    .stDeployButton {
        display: none;
    }
    
    [data-testid="stHeader"] {
        display: none;
    }
    
    /* Back to Home button styling */
    .back-home-btn {
        display: inline-block;
        padding: 10px 20px;
        margin-bottom: 20px;
        background: linear-gradient(135deg, #00d4ff 0%, #00f5e4 100%);
        color: white;
        text-decoration: none;
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0, 212, 255, 0.3);
    }
    
    .back-home-btn:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0, 212, 255, 0.5);
    }
</style>
'''
st.markdown(hide_ui_css, unsafe_allow_html=True)

# Back to Home button
st.markdown(
    '<a href="https://YOUR-VERCEL-URL.vercel.app" class="back-home-btn" target="_self">← Back to Home</a>',
    unsafe_allow_html=True
)

# Background styling
page_bg_img = '''
<style>
    [data-testid="stAppViewContainer"] {
        background-image: url("https://github.com/SHAIK-RAIYAN-2022-CSE/malaria/blob/main/Images-free-abstract-minimalist-wallpaper-HD.jpg?raw=true");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }
    [data-testid="stHeader"] {
        background: rgba(0, 0, 0, 0);
    }
    .block-container {
        max-width: 700px;
        margin: 50px auto;
        padding: 25px;
        border: 2px solid #ccc;
        border-radius: 15px;
        background: rgba(0, 0, 0, 0.5);
        backdrop-filter: blur(12px);
        box-shadow: 0px 6px 24px rgba(0, 0, 0, 0.8);
    }
    input {
        background-color: white !important;
        color: black !important;
        border-radius: 10px;
        border: 1px solid #ccc;
        padding: 10px;
        font-size: 16px;
    }
    .stButton>button {
        background-color: #FF6347;
        color: white;
        font-size: 18px;
        padding: 12px 28px;
        border-radius: 10px;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: white;
        color: #FF6347;
        border: 2px solid #FF6347;
    }
    h1, h2, h3, h4, h5, h6, p {
        color: white !important;
        text-align: center;
    }
</style>
'''
st.markdown(page_bg_img, unsafe_allow_html=True)

# Title
st.markdown("<h1>🔍 Diabetes Prediction using Machine Learning</h1>", unsafe_allow_html=True)

# Location input
state = st.selectbox(
    'Select your location (Indian State)', 
    ['', 'Andhra Pradesh', 'Arunachal Pradesh', 'Assam', 'Bihar', 'Chhattisgarh', 
     'Goa', 'Gujarat', 'Haryana', 'Himachal Pradesh', 'Jharkhand', 'Karnataka', 
     'Kerala', 'Madhya Pradesh', 'Maharashtra', 'Manipur', 'Meghalaya', 'Mizoram', 
     'Nagaland', 'Odisha', 'Punjab', 'Rajasthan', 'Sikkim', 'Tamil Nadu', 
     'Telangana', 'Tripura', 'Uttar Pradesh', 'Uttarakhand', 'West Bengal']
)

# Collect user input
col1, col2 = st.columns(2)

with col1:
    Pregnancies = st.number_input('Number of Pregnancies', min_value=0, max_value=20, value=1)
    BloodPressure = st.number_input('Blood Pressure value', min_value=0, max_value=200, value=70)
    Insulin = st.number_input('Insulin Level', min_value=0, max_value=800, value=100)
    DiabetesPedigreeFunction = st.number_input('Diabetes Pedigree Function value', min_value=0.0, max_value=2.5, value=0.5, step=0.01)

with col2:
    Glucose = st.number_input('Glucose Level', min_value=0, max_value=200, value=100)
    SkinThickness = st.number_input('Skin Thickness value', min_value=0, max_value=100, value=20)
    BMI = st.number_input('BMI value', min_value=0.0, max_value=60.0, value=22.0, step=0.1)
    Age = st.number_input('Age of the Person', min_value=1, max_value=120, value=30)

# Prediction logic
if st.button('Get Diabetes Test Result 🧪'):
    if state == '':
        st.error("Please select your location.")
    else:
        diab_prediction = diabetes_model.predict(
            [[Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]]
        )
        if diab_prediction[0] == 1:
            st.error('🚨 The person is diabetic.')
        else:
            st.success('✅ The person is not diabetic.')
