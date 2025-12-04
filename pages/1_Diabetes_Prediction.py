import os
import pickle
import streamlit as st

st.set_page_config(page_title="Diabetes Prediction", layout="wide", page_icon="🔍")

working_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(working_dir)
model_path = os.path.join(parent_dir, 'models', 'diabete_model.sav')
diabetes_model = pickle.load(open(model_path, 'rb'))

st.markdown("""
<style>
    [data-testid="stSidebar"] {display: none;}
    header {visibility: hidden;}
    .stDeployButton {display: none;}
    [data-testid="stHeader"] {display: none;}
    
    .back-home-btn {
        display: inline-block;
        padding: 10px 20px;
        margin-bottom: 20px;
        background: linear-gradient(135deg, #00d4ff 0%, #00f5e4 100%);
        color: white !important;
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

    [data-testid="stAppViewContainer"] {
        background-image: url("https://github.com/SHAIK-RAIYAN-2022-CSE/malaria/blob/main/Images-free-abstract-minimalist-wallpaper-HD.jpg?raw=true");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }
    .block-container {
        max-width: 800px;
        margin: 50px auto;
        padding: 25px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        background: rgba(0, 0, 0, 0.6);
        backdrop-filter: blur(10px);
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
    }
    input {
        background-color: rgba(255, 255, 255, 0.9) !important;
        color: black !important;
        border-radius: 5px;
        padding: 10px;
    }
    .stButton>button {
        background: linear-gradient(135deg, #FF6347 0%, #ff4757 100%);
        color: white;
        border: none;
        width: 100%;
        padding: 12px;
        border-radius: 8px;
        font-weight: bold;
    }
    h1, h2, h3, p, label, .stSelectbox label, .stNumberInput label {
        color: white !important;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<a href="https://debug-your-disease.vercel.app" class="back-home-btn" target="_self">← Back to Home</a>', unsafe_allow_html=True)

st.markdown("<h1>🔍 Diabetes Prediction</h1>", unsafe_allow_html=True)

state = st.selectbox(
    'Select your location (Indian State)', 
    ['', 'Andhra Pradesh', 'Arunachal Pradesh', 'Assam', 'Bihar', 'Chhattisgarh', 
     'Goa', 'Gujarat', 'Haryana', 'Himachal Pradesh', 'Jharkhand', 'Karnataka', 
     'Kerala', 'Madhya Pradesh', 'Maharashtra', 'Manipur', 'Meghalaya', 'Mizoram', 
     'Nagaland', 'Odisha', 'Punjab', 'Rajasthan', 'Sikkim', 'Tamil Nadu', 
     'Telangana', 'Tripura', 'Uttar Pradesh', 'Uttarakhand', 'West Bengal']
)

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

if st.button('Get Diabetes Test Result'):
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