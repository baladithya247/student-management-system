from fastapi import FastAPI,Depends,HTTPException
from models import Student
from database import engine,SessionLocal
import database_models
from sqlalchemy.orm import Session


app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

database_models.Base.metadata.create_all(bind=engine)

students = [
    Student(id=1,name="Baladithya",age=21,course="GenAI",email="baladithya24@email"),
    Student(id=2,name="Rohith",age=21,course="GenAI",email="rohith37@email"),
    Student(id=3,name="Sai",age=21,course="GenAI",email="sai25@email"),
    Student(id=4,name="Koti",age=21,course="GenAI",email="koti37@email"),
]

def init_db():
    db = SessionLocal()
    count = db.query(database_models.Student).count()

    if count == 0:
        for student in students:
            db.add(database_models.Student(**student.model_dump()))
        db.commit()

init_db()

@app.get("/")
def greet():
    return {"message": "Welcome to the Student Management API"} 

# ================= GET ALL STUDENTS =================

@app.get("/students")
def get_all_students(db : Session = Depends(get_db)):
    # db = Session()
    db_students = db.query(database_models.Student).all()
    return db_students

# ================= GET STUDENT BY ID =================

@app.get("/students/{id}")
def get_student_id(id : int, db : Session = Depends(get_db)):
    db_student = db.query(database_models.Student).filter(database_models.Student.id == id).first()
    if db_student:
        return db_student
    raise HTTPException(status_code=404, detail="Student not found")
        
# ================= ADD NEW STUDENT =================

@app.post("/students")
def add_Student(student : Student, db : Session = Depends(get_db)):
    db.add(database_models.Student(**student.model_dump()))
    db.commit()
    return "Student added successfully"

# ================= UPDATE STUDENT =================

@app.put("/students/{id}")
def update_students(id : int,student:Student, db : Session = Depends(get_db)):
    db_student = db.query(database_models.Student).filter(database_models.Student.id == id).first()
    if  db_student:
        db_student.name = student.name
        db_student.age = student.age
        db_student.course = student.course
        db_student.email = student.email
        db.commit()
        db.refresh(db_student)
        return "Student updated successfully"
    else:
        raise HTTPException(status_code=404, detail="Student not found")
        
# ================= DELETE STUDENT =================

@app.delete("/students/{id}")
def delete_student(id : int, db : Session = Depends(get_db)):
    db_student = db.query(database_models.Student).filter(database_models.Student.id == id).first()
    if db_student:
        db.delete(db_student)
        db.commit()
        return "Student deleted successfully"
    else:
        raise HTTPException(status_code=404, detail="Student not found")