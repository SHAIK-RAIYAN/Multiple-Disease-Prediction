import os
import pickle
import streamlit as st

st.set_page_config(page_title="Parkinson's Prediction", layout="wide", page_icon="🧠")

working_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(working_dir)

model_path = os.path.join(parent_dir, 'models', 'parkinson_model.sav')
parkinsons_model = pickle.load(open(model_path, 'rb'))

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

# Page title
st.title("Parkinson's Disease Prediction using ML")

# Adding CSS styles
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://raw.githubusercontent.com/SHAIK-RAIYAN-2022-CSE/malaria/main/Images-free-abstract-minimalist-wallpaper-HD.jpg");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    background-attachment: fixed;
}
[data-testid="stHeader"] {
    background: rgba(0, 0, 0, 0);
}
.block-container {
    background: rgba(0, 0, 0, 0.7);
    padding: 30px;
    border: 2px solid #ccc;
    border-radius: 15px;
    max-width: 800px;
    margin: auto;
    backdrop-filter: blur(10px);
    box-shadow: 0px 6px 24px rgba(0, 0, 0, 0.8);
}
.stButton>button {
    background-color: #FF6347;
    color: white;
    font-size: 18px;
    padding: 12px 28px;
    border-radius: 10px;
    border: none;
    transition: 0.3s;
}
.stButton>button:hover {
    background-color: white;
    color: #FF6347;
    border: 2px solid #FF6347;
}
h1, h2, h3, h4, h5, h6, p {
    color: white;
    text-align: center;
}
input {
    background-color: white !important; /* Set input background to white */
    color: black !important; /* Set input text color to black */
    border: 1px solid #FF6347; /* Border color */
    border-radius: 5px; /* Rounded corners */
    padding: 10px; /* Padding inside the input box */
}
</style>
""", unsafe_allow_html=True)

# Location input
state = st.selectbox(
    'Select your location (Indian State)', 
    ['', 'Andhra Pradesh', 'Arunachal Pradesh', 'Assam', 'Bihar', 'Chhattisgarh',
     'Goa', 'Gujarat', 'Haryana', 'Himachal Pradesh', 'Jharkhand', 'Karnataka',
     'Kerala', 'Madhya Pradesh', 'Maharashtra', 'Manipur', 'Meghalaya', 'Mizoram',
     'Nagaland', 'Odisha', 'Punjab', 'Rajasthan', 'Sikkim', 'Tamil Nadu',
     'Telangana', 'Tripura', 'Uttar Pradesh', 'Uttarakhand', 'West Bengal']
)

# Input fields in columns
col1, col2, col3 = st.columns(3)

# Grouping inputs for each column
input_groups = [
    # Column 1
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
    # Column 2
    [
        ('MDVP:RAP', 0.3, 0.0, 1.0, 0.01),
        ('MDVP:PPQ', 0.4, 0.0, 1.0, 0.01),
        ('Jitter:DDP', 0.1, 0.0, 1.0, 0.01),
        ('MDVP:Shimmer', 0.5, 0.0, 1.0, 0.01),
        ('MDVP:Shimmer(dB)', 0.2, 0.0, 1.0, 0.01),
        ('D2', 2.0, 0.0, 5.0, 0.1),
        ('PPE', 0.5, 0.0, 1.0, 0.01)
    ],
    # Column 3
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

# Create text inputs dynamically and distribute them across the columns
input_values = {}

for idx, group in enumerate(input_groups):
    col = [col1, col2, col3][idx]
    for label, default, min_val, max_val, step in group:
        input_values[label] = col.number_input(label, value=default, min_value=min_val, max_value=max_val, step=step)

# Prediction logic
parkinsons_diagnosis = ''

# Creating a button for Prediction    
if st.button("Parkinson's Test Result"):
    if state == '':
        st.error("Please select your location.")
    else:
        try:
            # Ensure we use the correct keys from input_values
            input_data = [float(input_values[label]) for label in input_values]
            parkinsons_prediction = parkinsons_model.predict([input_data])                          
            
            if (parkinsons_prediction[0] == 1):
                parkinsons_diagnosis = "The person has Parkinson's disease"
            else:
                parkinsons_diagnosis = "The person does not have Parkinson's disease"
        except ValueError:
            parkinsons_diagnosis = "Please enter valid numerical values in all fields."
        except KeyError as e:
            parkinsons_diagnosis = f"Error: Missing input value for {e}."

# Display the result
if parkinsons_diagnosis:
    st.success(parkinsons_diagnosis)
