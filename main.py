# server running command : uvicorn main:app
# Server with auto restart : uvicorn main:app --reload

# API : http://subdomain.website.com/students
# Base URL : http://subdomain.website.com
# API Endpoint : /students
# Path Parameter : /students/1



from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import psycopg2  #postgresql adaptor for sql connection

app = FastAPI()

# Allow the browser-based frontend to call the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # change to your domain in production
    allow_methods=["*"],
    allow_headers=["*"],
)
#database connection
connection =  psycopg2.connect(
    host = "localhost",   # localhost or 127.0.0.1
    port = 5432,
    database = "postgres",
    user = "postgres", #default username is postgres means administrator 
    password = "vedant"
)

cursor = connection.cursor() #create cursor object
# use of cursor = execute the queries

class Student(BaseModel):
    name: str
    age: int
    domain: str

class PatchStudent(BaseModel):
    name:  str = None
    age: int = None
    domain: str = None

# Decorator creation , we create them using the @ symbol followed by the decorator name and protocols ...
@app.get("/students")
def get_users():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    result = []
    for row in rows: 
        result.append({
            "id":row[0],
            "name":row[1],
            "age":row[2],
            "domain":row[3]
        })
    print(result)
    return result

# Get Single Students
@app.get("/students/{students_id}")
def get_single_students(students_id: int):    #(id : int ) --> type hinting
    cursor.execute("SELECT * FROM students WHERE id = %s", (students_id,))
    row = cursor.fetchone()
    if row:
        return {
            "id": row[0],
            "name": row[1],
            "age": row[2],
            "domain": row[3]
        }
    return {"error": "User not found"}

# datatype of `rows` is list and `list` is tuple
@app.get("/posts")
def get_items():
    return {"message":"Sample Text"}


# create a Student Record (insert into database)
@app.post("/students")
def create_student(student: Student):
    cursor.execute("INSERT INTO students (name, age, course) VALUES (%s, %s, %s) RETURNING id",(student.name, student.age, student.domain))
    connection.commit()
    return {
        "message": "Student created Successfully"
    }
    
#Update Student Record
@app.put("/students/{students_id}")
def update_student(students_id: int, student: Student):
    cursor.execute("UPDATE students SET name = %s, age = %s, course = %s WHERE id = %s", (student.name, student.age, student.domain, students_id))
    connection.commit()
    return {
        "message": "Student updated Successfully ! "
    }
    
    
#Partial Update Student Record
@app.patch("/students/{students_id}")
def partial_update(students_id: int, student: PatchStudent):
    if(student.name != None ): 
        cursor.execute("UPDATE students SET name = %s WHERE id = %s", (student.name, students_id))
        connection.commit()
        
    if(student.age != None ): 
        cursor.execute("UPDATE students SET age = %s WHERE id = %s", (student.age, students_id))
        connection.commit()

    if(student.domain != None ): 
        cursor.execute("UPDATE students SET domain = %s WHERE id = %s", (student.domain, students_id))
        connection.commit()
    return {
        "message": "Student data partially updated Successfully "
    }
    
#Delete Student Record
@app.delete("/students/{students_id}")
def delete_student(students_id: int):
    cursor.execute("DELETE FROM students WHERE id = %s", (students_id,))
    connection.commit()
    return {
        "message": "Student deleted Successfully ! "
    }