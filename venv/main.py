import numpy as np  
import streamlit as st
import joblib
model=joblib.load('cure_prediction_model.pkl')  
st.title("patients cure prediction")
st.write("enter patient details whether they cured or not")
age=st.number_input("enter your age",min_value=0,max_value=120)
gender=st.selectbox("gender",(0,1))
blood_type=st.selectbox("blood_type",('A+','A-','B+','B-','AB+','AB-','O+','O-'))
medical_condition_map=st.selectbox("medical_condition",("Diabetes", "Hypertension", "Cancer", "Asthma"))  
test_results=st.selectbox("test result",(" select Testresult","normal","abnormal","Inconclusive"))
# age_encoder=1 if gender=='male' else 0
# blood_type_map={'A+':0,'A-':1,'B+':2,'B-':3,'AB+':4,'AB-':5,'O+':6,'O-':7} 
# blood_type_encode=blood_type_map['blood_type']
# condition_encode=medical_condition_map['medical_condition'] 
features=np.array([[age,gender,blood_type,medical_condition_map,test_results]])
if st.button("predict"):
    prediction=model.predict(features)
    if prediction[0]==1:
        st.success("The patient is likely to be cured.")
    else:
        st.error(" The patient is not likely to be cured.")

