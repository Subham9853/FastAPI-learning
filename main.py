from fastapi import FastAPI, HTTPException, Path, Query
from pydantic import BaseModel, field_validator, computed_field, Field, EmailStr
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI()



"""
HTTP Method:
1. GET -> to just show or display any message on the website or the page
or on the applicatioon.
"""

@app.get('/')  # Endpoint -> where the welcome message is displayed
def greet():
    return {"message": "Hello and Welcome to Sheryians AI School"}


@app.get('/hello')
def hello():
    return {"message": "This is Hello Page"}


# Helper Function 1.
def load_data():
    with open("students.json", "r") as file:
        return json.load(file)


@app.get('/student')
def student():
    return load_data()

"""
PATH - PARAMETERS
student_id -> This is our Path Parameter.
"""
@app.get("/students/{student_id}")
def get_id(
    student_id : str = Path(...,description="The Id of the student",
    examples=["S001"])
    ):
    data = load_data()
    
    if student_id not in data:
        raise HTTPException(
            status_code=404,
            detail=f"Student with Id '{student_id}' not found"
        )
    return data[student_id]
