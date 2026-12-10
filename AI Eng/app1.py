from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

templates = Jinja2Templates(directory="templates")

app = FastAPI()

students = [
    {
        "name": "Rahul",
        "age": 20,
        "branch": "CSE",
        "marks": 85
    },
    {
        "name": "Aman",
        "age": 21,
        "branch": "IT",
        "marks": 90
    },
    {
        "name": "Priya",
        "age": 19,
        "branch": "ECE",
        "marks": 88
    }
]

@app.get("/")
def show(request : Request):
    return templates.TemplateResponse(request, "home.html")

#@app.get("/batch")
#def show_s():
#    return student["age"]

@app.get("/batch/{id}")
def show_s(id : str):
    for s in students:
        if(s.get("name") == id):
            return s

    return {"message" : "not found"}


