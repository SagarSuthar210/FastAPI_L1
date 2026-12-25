from fastapi import FastAPI, Request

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

@app.get("/batch/{id}")
def show_s(id : str):
    for s in students:
        if(s.get("name") == id):
            global cur
            cur = s
            return {"original : ": s}
     
    

    return {"message" : "not found"}

@app.post("/")
def update():
    cur["name"] = cur["name"] + "shamra"
    cur["age"] = 99
    return {"updated: ": cur}

