import os
import pickle
import streamlit as st

st.set_page_config(page_title="Parkinson's Prediction", layout="wide", page_icon="🧠")

working_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(working_dir)
model_path = os.path.join(parent_dir, 'models', 'parkinson_model.sav')
parkinsons_model = pickle.load(open(model_path, 'rb'))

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

st.markdown("<h1>🧠 Parkinson's Disease Prediction</h1>", unsafe_allow_html=True)

state = st.selectbox(
    'Select your location (Indian State)', 
    ['', 'Andhra Pradesh', 'Arunachal Pradesh', 'Assam', 'Bihar', 'Chhattisgarh',
     'Goa', 'Gujarat', 'Haryana', 'Himachal Pradesh', 'Jharkhand', 'Karnataka',
     'Kerala', 'Madhya Pradesh', 'Maharashtra', 'Manipur', 'Meghalaya', 'Mizoram',
     'Nagaland', 'Odisha', 'Punjab', 'Rajasthan', 'Sikkim', 'Tamil Nadu',
     'Telangana', 'Tripura', 'Uttar Pradesh', 'Uttarakhand', 'West Bengal']
)

col1, col2, col3 = st.columns(3)

input_groups = [
    [
        ('MDVP:Fo(Hz)', 150.0, 0.0, 300.0, 0.1),
        ('MDVP:Fhi(Hz)', 200.0, 0.0, 300.0, 0.1),
        ('MDVP:Flo(Hz)', 100.0, 0.0, 300.0, 0.1),
        ('MDVP:Jitter(%)', 0.5, 0.0, 5.0, 0.01),
        ('MDVP:Jitter(Abs)', 0.002, 0.0, 0.1, 0.0001),
        ('DFA', 0.5, 0.0, 1.0, 0.01),
        ('spread1', 0.5, 0.0, 1.0, 0.01),
        ('spread2', 0.5, 0.0, 1.0, 0.01),
    ],
    [
        ('MDVP:RAP', 0.3, 0.0, 1.0, 0.01),
        ('MDVP:PPQ', 0.4, 0.0, 1.0, 0.01),
        ('Jitter:DDP', 0.1, 0.0, 1.0, 0.01),
        ('MDVP:Shimmer', 0.5, 0.0, 1.0, 0.01),
        ('MDVP:Shimmer(dB)', 0.2, 0.0, 1.0, 0.01),
        ('D2', 2.0, 0.0, 5.0, 0.1),
        ('PPE', 0.5, 0.0, 1.0, 0.01)
    ],
    [
        ('Shimmer:APQ3', 0.3, 0.0, 1.0, 0.01),
        ('Shimmer:APQ5', 0.4, 0.0, 1.0, 0.01),
        ('MDVP:APQ', 0.5, 0.0, 1.0, 0.01),
        ('Shimmer:DDA', 0.3, 0.0, 1.0, 0.01),
        ('NHR', 0.2, 0.0, 1.0, 0.01),
        ('HNR', 20.0, 0.0, 50.0, 0.1),
        ('RPDE', 0.3, 0.0, 1.0, 0.01),
    ]
]

input_values = {}

for idx, group in enumerate(input_groups):
    col = [col1, col2, col3][idx]
    for label, default, min_val, max_val, step in group:
        input_values[label] = col.number_input(label, value=default, min_value=min_val, max_value=max_val, step=step)

if st.button("Parkinson's Test Result"):
    if state == '':
        st.error("Please select your location.")
    else:
        try:
            input_data = [float(input_values[label]) for label in input_values]
            parkinsons_prediction = parkinsons_model.predict([input_data])                                  
            
            if (parkinsons_prediction[0] == 1):
                st.error("The person has Parkinson's disease")
            else:
                st.success("The person does not have Parkinson's disease")
        except ValueError:
            st.error("Please enter valid numerical values in all fields.")
        except KeyError as e:
            st.error(f"Error: Missing input value for {e}.")