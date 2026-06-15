import streamlit as st 
import pickle

# 1. Load the saved vectorizer and model
encoder = pickle.load(open('encoder.pkl','rb'))
model = pickle.load(open('model.pkl','rb'))

st.title('Salary Predictor')

# 2. Get user input
input_education_level = st.selectbox(
    "Select Education Level",
    ["Bachelor's", "Master's", "PhD"]
)
input_job_title = st.selectbox("Enter Job title", ['Software Engineer', 'Data Analyst', 'Senior Manager', 'Sales Associate',
                      'Director','Marketing Analyst', 'Product Manager','Sales Manager', 'Marketing Coordinator', 
                      'Senior Scientist', 'Senior Software Architect', 'Junior Research Scientist', 'Senior Financial Manager',   
                      'Senior HR Specialist', 'Senior Data Engineer', 'Junior Operations Coordinator', 'Director of HR', 
                      'Senior Operations Coordinator', 'Junior Financial Advisor', 'Director of Engineering'])

input_experience = st.number_input("Enter experience")

import pandas as pd

input_data = pd.DataFrame({
    'Education Level': [input_education_level],
    'Job Title': [input_job_title],
    'Years of Experience': [input_experience]
})

#3. submit button
if st.button("PREDICT") :
    if ( input_job_title == "" ) or ( input_education_level == ""):
        st.warning("Please fill all the necessary details")
    else:
        encoded_input = encoder.transform(input_data)
        result = model.predict(encoded_input)

        #4. Display Result
        st.header(f"Monthly Salary: {result[0]}")