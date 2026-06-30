from fastapi import FastAPI


app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]


@app.get("/courses")
def get_courses():
    return{
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }

@app.get("/courses/search")
def filter_courses(mode : str | None = None, category: str | None = None):
    result = courses
    
    if mode:
        result = [course for course in result if course["mode"] == mode]

    if category:
        result = [course for course in result if course["category"] == category]
    return {
        "message": "Lọc khóa học thành công ",
        "data": result
    }
@app.get("/courses/{course_id}")
def get_course_by_id(course_id:int):
    course_search = next((course for course in courses if course["id"] == course_id),None)
    if course_search is None:
        return{
            "message": "Không tìm thấy khóa học"
        }
    return {
        "message": "Tìm thấy khóa học",
        "data": course_search
    }
        
