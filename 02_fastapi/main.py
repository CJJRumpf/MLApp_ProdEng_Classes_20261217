from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()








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





# Pydantic model used as the POST request body
class User(BaseModel):
    name: str
    age: int
    admin: bool = False

# POST endpoint: FastAPI validates the JSON body with the User model
@app.post("/users")
def create_user(user: User):
    return {"message": f"How are you {user.name}? You are {user.age} years old."}




class InputText(BaseModel):
    text: str

@app.post("/text")
def create_text(input_text: InputText):
    new_text = input_text.text.upper()
    return {"message": new_text}