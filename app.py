
from fastapi import FastAPI , HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

class student(BaseModel):
    id:int 
    name:str
    author:str

class studentCreate(BaseModel):
    name: str
    author: str

db = [
    {"id": 1, "name": "Saniya"},
    {"id": 2, "name": "Durva"}
]

@app.post("/students", response_model=student, status_code=201)
def create_student(student : studentCreate):
    new_id = max(item["id"] for item in db) + 1 if db else 1
    new_student = {"id": new_id, **student.dict()}
    db.append(new_student)
    return new_student

@app.get("/students",response_model=List[student])
def get_students():
    return db

@app.get("/")
def home():
    return "Hello User!!!"

@app.get('/students/{student_id}', response_model=student)
def get_student(student_id : int):
    for student in db:
        if student['id'] == student_id:
            return student
    raise HTTPException(status_code=404,detail= "student not found")

@app.put('/students/{student_id}',response_model=student)
def update_student(student_id : int , updated_student : studentCreate):
    for index, student in enumerate(db):
        if student['id']== student_id:
            db[index]["name"]= updated_student.name
            return db[index]
    raise HTTPException(status_code=404, detail="student not found")

@app.delete('/students/{student_id}',status_code=204)
def delete_student(student_id: int):
    for index , student in enumerate(db):
        if student['id'] == student_id:
            del db[index]
            return {"message": "student Deleted"}
    raise HTTPException(status_code=404, detail=" student not found")