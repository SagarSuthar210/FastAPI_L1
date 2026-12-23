# from fastapi import Request, FastAPI

# app = FastAPI()

# @app.post("/")
# def display(a: int, b: int):
#     return a+b

# @app.get("/")
# def get_display(a: int, b: int):
#     return display(a, b)

from fastapi import Request, FastAPI

app = FastAPI()

arr = [0, 0]

@app.post("/")
def update(a: int, b: int):
    global arr 
    arr = [a, b]
    return arr

arr = update(arr[0], arr[1])

@app.get("/")
def get_display():
    print(arr)