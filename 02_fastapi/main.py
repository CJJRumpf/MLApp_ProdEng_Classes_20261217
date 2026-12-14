from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


# Pydantic model used as the POST request body
class User(BaseModel):
    name: str
    age: int
    admin: bool = False


# Basic GET endpoint
@app.get("/")
def read_root():
    return {"message": "Hello, World!"}



@app.get("/sum")
def read_sum(a: int, b: int):
    c = a + b
    return {"message": f"How are you? The sum of {a} and {b} is {c}."}



@app.get("/greeting/{name}")
def read_greeting(name: str):
    return {"message": f"Hello, {name} how are you!?"}



# POST endpoint: FastAPI validates the JSON body with the User model
@app.post("/users")
def create_user(user: User) -> User:
    return user
