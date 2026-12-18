from fastapi import FastAPI, Query

app = FastAPI(
    title="Starter API",
    description="A small FastAPI app with root, path parameter, and query parameter endpoints.",
    version="1.0.0",
)


@app.get("/", summary="Root welcome endpoint")
def read_root():
    return {
        "status": "ok",
        "message": "Welcome to the FastAPI starter app!",
    }


@app.get("/greet/{name}", summary="Greet a user by name")
def greet_user(
    name: str,
    excited: bool = Query(
        default=False,
        description="Set to true to add extra enthusiasm to the greeting.",
    ),
):
    punctuation = "!" if excited else "."
    return {
        "name": name,
        "excited": excited,
        "greeting": f"Hello, {name}{punctuation}",
    }


"""""
OUTPUT:
======
copy the url from terminal and try with below options:
    1et's consider url return =  http://127.0.0.1:8000

def read_root():
    1.  http://127.0.0.1:8000/ 

 def greet_user()
    2.  http://127.0.0.1:8000/greet/bakki
    3.  http://127.0.0.1:8000/greet/Bakki!
    4.  http://127.0.0.1:8000/greet/Bakki.

def greet_user() excited:
    5.  http://127.0.0.1:8000/greet/Bakki?excited=true
    6. http://127.0.0.1:8000/greet/Bakki?excited=true
""" ""
