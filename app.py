import streamlit as st
import pickle
import numpy as np

# 1. Load the saved Random Forest Model
model = pickle.load(open('fetal_health_rf_model.pkl', 'rb'))

# 2. Set the Title and Description of the Web App
st.title("👶 Fetal Health AI Monitor")
st.write("Enter the patient's medical test details on the left sidebar to predict the fetal health status.")

# 3. Create a Sidebar for User Inputs (Doctor's input)
st.sidebar.header("Enter Medical Data")
baseline_value = st.sidebar.slider("Baseline Heart Rate", 100.0, 160.0, 120.0)
accelerations = st.sidebar.slider("Accelerations", 0.0, 0.02, 0.0)
fetal_movement = st.sidebar.slider("Fetal Movement", 0.0, 0.5, 0.0)
uterine_contractions = st.sidebar.slider("Uterine Contractions", 0.0, 0.02, 0.0)
light_decelerations = st.sidebar.slider("Light Decelerations", 0.0, 0.02, 0.0)

# 4. Prepare the input data (21 features needed for the model)
# We use 5 key features from the user and pad the remaining 16 with default values (0) for this demo
input_data = (baseline_value, accelerations, fetal_movement, uterine_contractions, light_decelerations, 
              0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)

# 5. Convert input data to numpy array and reshape it for a single prediction
input_data_reshaped = np.asarray(input_data).reshape(1, -1)

# 6. Create a Predict Button
if st.button("Predict Fetal Health 🚀"):
    prediction = model.predict(input_data_reshaped)
    
    # 7. Display the Output based on model's prediction
    st.markdown("### Prediction Result:")
    if prediction[0] == 1.0:
        st.success("🟢 NORMAL: The fetus is healthy and safe.")
    elif prediction[0] == 2.0:
        st.warning("🟡 SUSPECT: Slight abnormalities detected. Needs medical observation.")
    else:
        st.error("🔴 PATHOLOGICAL: High Risk! Immediate medical attention required.")
