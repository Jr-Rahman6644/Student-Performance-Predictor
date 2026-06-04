
from fastapi import FastAPI
from pydantic import BaseModel
import joblib

app = FastAPI(title="Student Performance Predictor")

model = joblib.load("model/student_model.pkl")

class StudentInput(BaseModel):
    gender:int
    race:int
    parental_education:int
    lunch:int
    preparation_course:int
    reading_score:int
    writing_score:int

@app.get("/")
def root():
    return {"status":"ok"}

@app.post("/predict")
def predict(student: StudentInput):
    features = [[
        student.gender,
        student.race,
        student.parental_education,
        student.lunch,
        student.preparation_course,
        student.reading_score,
        student.writing_score
    ]]
    result = float(model.predict(features)[0])
    return {"predicted_math_score": round(result,2)}
