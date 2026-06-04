import streamlit as st
import requests

st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Student Performance Predictor")
st.markdown(
    "Enter student information below and click **Predict Score**."
)

# ---------- Mappings ----------

gender = st.selectbox(
    "Gender",
    ["Female", "Male"]
)

gender_value = {
    "Female": 0,
    "Male": 1
}[gender]

race = st.selectbox(
    "Race / Ethnicity",
    [
        "Group A",
        "Group B",
        "Group C",
        "Group D",
        "Group E"
    ]
)

race_value = {
    "Group A": 0,
    "Group B": 1,
    "Group C": 2,
    "Group D": 3,
    "Group E": 4
}[race]

parental = st.selectbox(
    "Parental Education",
    [
        "Bachelor's Degree",
        "Master's Degree",
        "Associate Degree",
        "Some College",
        "High School",
        "Some High School"
    ]
)

parental_value = {
    "Bachelor's Degree": 0,
    "Master's Degree": 1,
    "Associate Degree": 2,
    "Some College": 3,
    "High School": 4,
    "Some High School": 5
}[parental]

lunch = st.selectbox(
    "Lunch Type",
    [
        "Standard",
        "Free/Reduced"
    ]
)

lunch_value = {
    "Standard": 1,
    "Free/Reduced": 0
}[lunch]

prep = st.selectbox(
    "Preparation Course",
    [
        "Completed",
        "None"
    ]
)

prep_value = {
    "Completed": 1,
    "None": 0
}[prep]

st.divider()

col1, col2 = st.columns(2)

with col1:
    reading = st.slider(
        "Reading Score",
        0,
        100,
        70
    )

with col2:
    writing = st.slider(
        "Writing Score",
        0,
        100,
        70
    )

if st.button("🚀 Predict Score", use_container_width=True):

    payload = {
        "gender": gender_value,
        "race": race_value,
        "parental_education": parental_value,
        "lunch": lunch_value,
        "preparation_course": prep_value,
        "reading_score": reading,
        "writing_score": writing
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json=payload,
            timeout=10
        )

        result = response.json()

        score = result["predicted_math_score"]

        st.success(
            f"Predicted Math Score: {score}"
        )

        if score >= 80:
            st.balloons()
            st.success(
                "Excellent performance expected."
            )

        elif score >= 60:
            st.warning(
                "Good performance. Additional study could improve results."
            )

        else:
            st.error(
                "Performance improvement recommended."
            )

    except Exception as e:
        st.error(
            f"Could not connect to FastAPI server: {e}"
        )