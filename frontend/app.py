
import streamlit as st
import requests

st.title("Student Performance Predictor")

payload = {
    "gender": st.selectbox("Gender",[0,1]),
    "race": st.selectbox("Race",[0,1,2,3,4]),
    "parental_education": st.selectbox("Parental Education",[0,1,2,3,4,5]),
    "lunch": st.selectbox("Lunch",[0,1]),
    "preparation_course": st.selectbox("Preparation Course",[0,1]),
    "reading_score": st.slider("Reading Score",0,100,70),
    "writing_score": st.slider("Writing Score",0,100,70),
}

if st.button("Predict"):
    r = requests.post("http://127.0.0.1:8000/predict", json=payload)
    st.write(r.json())
