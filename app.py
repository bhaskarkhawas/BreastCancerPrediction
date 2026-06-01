import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open('brest_cancer.pkl', 'rb'))

# Page configuration
st.set_page_config(page_title="Breast Cancer Prediction", layout="wide")

# Title
st.title("Breast Cancer Prediction System")

st.write("Enter all 22 feature values below:")

# Feature names
feature_names = [
    'radius_mean',
    'texture_mean',
    'perimeter_mean',
    'area_mean',
    'smoothness_mean',
    'compactness_mean',
    'concavity_mean',
    'concave_points_mean',
    'symmetry_mean',
    'fractal_dimension_mean',
    'radius_se',
    'texture_se',
    'perimeter_se',
    'area_se',
    'smoothness_se',
    'compactness_se',
    'concavity_se',
    'concave_points_se',
    'symmetry_se',
    'fractal_dimension_se',
    'radius_worst',
    'texture_worst'
]

inputs = []

# Create 3 columns
col1, col2, col3 = st.columns(3)

# Display input fields in columns
for i, feature in enumerate(feature_names):

    if i % 3 == 0:
        value = col1.number_input(feature, value=0.0)
    elif i % 3 == 1:
        value = col2.number_input(feature, value=0.0)
    else:
        value = col3.number_input(feature, value=0.0)

    inputs.append(value)

# Prediction button
if st.button("Predict"):

    final_input = np.array([inputs])

    prediction = model.predict(final_input)

    if prediction[0] == 1:
        st.error("Cancer Detected")
    else:
        st.success("No Cancer Detected")