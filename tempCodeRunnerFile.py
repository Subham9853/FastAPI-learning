@app.get("/student/{student_id}")
def get_id(student_id:str):
    data = load_data()

    return data[student_id]