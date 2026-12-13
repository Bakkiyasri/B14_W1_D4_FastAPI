from fastapi import FastAPI, HTTPException

app = FastAPI(title="Basic Math API", version="1.0.0")


@app.get("/")
def root():
    return {"message": "Welcome to the Basic Math API. Go to /docs to test."}

# http://127.0.0.1:8000/add?a=10&b=5
@app.get("/add")       
def add(a: float, b: float): 
    return {"operation": "add", "a": a, "b": b, "result": a + b}

 # http://127.0.0.1:8000/subtract?a=10&b=5
@app.get("/subtract") 
def subtract(a: float, b: float):
    return {"operation": "subtract", "a": a, "b": b, "result": a - b}

# http://127.0.0.1:8000/multiply?a=10&b=5
@app.get("/multiply")
def multiply(a: float, b: float):
    return {"operation": "multiply", "a": a, "b": b, "result": a * b}

# http://127.0.0.1:8000/divide?a=10&b=5
@app.get("/divide")
def divide(a: float, b: float):
    if b == 0:
        raise HTTPException(status_code=400, detail="Cannot divide by zero")
    return {"operation": "divide", "a": a, "b": b, "result": a / b}