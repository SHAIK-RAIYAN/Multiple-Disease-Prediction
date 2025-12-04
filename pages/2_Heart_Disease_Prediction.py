import os
import pickle
import streamlit as st

st.set_page_config(page_title="Heart Disease Prediction", layout="wide", page_icon="❤️")

working_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(working_dir)
model_path = os.path.join(parent_dir, 'models', 'heart_diseases_model.sav')
heart_disease_model = pickle.load(open(model_path, 'rb'))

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
    input, select {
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

st.markdown("<h1>❤️ Heart Disease Prediction</h1>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    age = st.number_input('Age', min_value=1, max_value=120, value=30)
    
with col2:
    sex = st.selectbox('Sex', options=['Female', 'Male'], index=1)
    
with col3:
    cp = st.selectbox('Chest Pain types', options=['Typical Angina', 'Atypical Angina', 'Non-Anginal Pain', 'Asymptomatic'], index=0)
    
with col1:
    trestbps = st.number_input('Resting Blood Pressure', min_value=0, max_value=200, value=120)
    
with col2:
    chol = st.number_input('Serum Cholestoral in mg/dl', min_value=0, max_value=600, value=200)
    
with col3:
    fbs = st.selectbox('Fasting Blood Sugar > 120 mg/dl', options=['False', 'True'], index=0)
    
with col1:
    restecg = st.selectbox('Resting Electrocardiographic results', options=['Normal', 'Having ST-T wave abnormality', 'Showing probable or definite left ventricular hypertrophy'], index=0)
    
with col2:
    thalach = st.number_input('Maximum Heart Rate achieved', min_value=60, max_value=220, value=150)
    
with col3:
    exang = st.selectbox('Exercise Induced Angina', options=['No', 'Yes'], index=0)
    
with col1:
    oldpeak = st.number_input('ST depression induced by exercise', min_value=0.0, max_value=10.0, value=1.0)
    
with col2:
    slope = st.selectbox('Slope of the peak exercise ST segment', options=['Upsloping', 'Flat', 'Downsloping'], index=1)
    
with col3:
    ca = st.number_input('Major vessels colored by flourosopy', min_value=0, max_value=4, value=0)
    
with col1:
    thal = st.selectbox('thal: 0 = normal; 1 = fixed defect; 2 = reversible defect', options=['Normal', 'Fixed defect', 'Reversible defect'], index=0)

if st.button('Heart Disease Test Result'):
    heart_prediction = heart_disease_model.predict([[age, int(sex == 'Male'), int(cp == 'Typical Angina'), trestbps, chol, int(fbs == 'True'), int(restecg == 'Normal'), thalach, int(exang == 'Yes'), oldpeak, int(slope == 'Flat'), ca, int(thal == 'Normal')]])
    
    if (heart_prediction[0] == 1):
        st.error('The person is having heart disease')
    else:
        st.success('The person does not have any heart disease')