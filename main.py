from fastapi import FastAPI
import json
app = FastAPI()

def load_data():
    with open('patientData.json', 'r') as f:
        data = json.load(f)
    return data    

@app.get("/")
def read_root():
    return {"message":"Hello Welcome to Patient Management System"}

@app.get("/about")
def about():
    return {"Description":"This is a Patient Management System API built with FastAPI."}

@app.get("/patients")
def get_patients():
    data = load_data()
    return data