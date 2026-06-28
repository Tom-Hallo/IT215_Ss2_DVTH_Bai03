from fastapi import FastAPI

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

api = FastAPI()

@api.get("/students/active")
def getStudents():
    if students:
        return {
            "message" : "danh sách sinh viên đang học",
            "data" : students
        }
    else:
        return {
            "message" : "không có sinh viên nào đang học",
            "data" : students
        }