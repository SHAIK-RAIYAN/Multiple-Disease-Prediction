import os
import pickle
import streamlit as st

st.set_page_config(page_title="Typhoid Prediction", layout="wide", page_icon="💊")

working_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(working_dir)
model_path = os.path.join(parent_dir, 'models', 'Typhoid_model.sav')
Typhoid_project = pickle.load(open(model_path, 'rb'))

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
        max-width: 900px;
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

st.markdown("<h1>💊 Typhoid Disease Prediction</h1>", unsafe_allow_html=True)

state = st.selectbox(
    'Select your location (Indian State)', 
    ['', 'Andhra Pradesh', 'Arunachal Pradesh', 'Assam', 'Bihar', 'Chhattisgarh',
     'Goa', 'Gujarat', 'Haryana', 'Himachal Pradesh', 'Jharkhand', 'Karnataka',
     'Kerala', 'Madhya Pradesh', 'Maharashtra', 'Manipur', 'Meghalaya', 'Mizoram',
     'Nagaland', 'Odisha', 'Punjab', 'Rajasthan', 'Sikkim', 'Tamil Nadu',
     'Telangana', 'Tripura', 'Uttar Pradesh', 'Uttarakhand', 'West Bengal']
)

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    Fever = st.number_input('Fever (°F)', min_value=95, max_value=105, value=101, step=1)

with col2:
    Cough = st.selectbox('Cough', options=['No', 'Mild', 'Severe'], index=0)

with col3:
    Abdominal_Pain = st.selectbox('Abdominal Pain', options=['No', 'Yes'], index=0)

with col4:
    Nausea = st.selectbox('Nausea', options=['No', 'Yes'], index=0)

with col5:
    Vomiting = st.selectbox('Vomiting', options=['No', 'Yes'], index=0)

with col1:
    Body_Temperature_High = st.number_input('Body Temperature High (°F)', min_value=95, max_value=105, value=102, step=1)

with col2:
    Diarrhea = st.selectbox('Diarrhea', options=['No', 'Yes'], index=0)

with col3:
    Loss_of_Appetite = st.selectbox('Loss of Appetite', options=['No', 'Yes'], index=0)

with col4:
    Weakness = st.selectbox('Weakness', options=['No', 'Yes'], index=0)

def encode_input(value):
    if value == 'Yes':
        return 1
    elif value == 'No':
        return 0
    elif value == 'Mild':
        return 0.5
    elif value == 'Severe':
        return 2
    return value

if st.button('Typhoid Disease Test Button'):
    if state == '':
        st.error("Please select your location.")
    else:
        try:
            prediction = Typhoid_project.predict([[
                Fever, encode_input(Cough), encode_input(Abdominal_Pain),
                encode_input(Nausea), encode_input(Vomiting), Body_Temperature_High,
                encode_input(Diarrhea), encode_input(Loss_of_Appetite), encode_input(Weakness)
            ]])
            if prediction[0] == 1:
                st.error('The person is affected with Typhoid')
            else:
                st.success('The person is not affected with Typhoid')
        except ValueError as e:
            st.error(f"Prediction error: {str(e)}")