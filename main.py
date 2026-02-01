from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr
from typing import Dict

app = FastAPI()

# Data Model (Schema)
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    age: int

class User(UserCreate):
    id: int

users_db: Dict[int, User] = {}
current_user_id = 1

# CREATE → POST
@app.post("/users", status_code=status.HTTP_201_CREATED)
def create_user(user_data: UserCreate) -> User:
    global current_user_id

    new_user = User(
        id=current_user_id,
        name=user_data.name,
        email=user_data.email,
        age=user_data.age
    )

    users_db[current_user_id] = new_user
    current_user_id += 1

    return new_user

# READ → GET (all users)
@app.get("/users")
def get_all_users() -> Dict[int, User]:
    return users_db

# READ → GET (single user)
@app.get("/users/{user_id}")
def get_user(user_id: int) -> User:
    if user_id not in users_db:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "User Not Found in the DB"
        )
    return users_db[user_id]

# UPDATE → PUT
@app.put("/users/{user_id}")
def update_user(user_id: int, user_data: UserCreate) -> User:
    if user_id not in users_db:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail="User Not Found in the DB"
        )

    updated_user = User(
        id = user_id,
        name = user_data.name,
        email = user_data.email,
        age = user_data.age
    )
    users_db[user_id] = updated_user
    
    return updated_user

# DELETE → DELETE
@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int) -> None:
    if user_id not in users_db:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail = "User not in the db"
        )
    del users_db[user_id]
    
