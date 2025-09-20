from fastapi import FastAPI, Depends
from pydantic import BaseModel, EmailStr

# ✅ Fix: FastAPI, not FastApi (capital 'P', not 'p')
app = FastAPI()

class UserSignup(BaseModel):
    username: str
    email: EmailStr
    password: str

class Settings(BaseModel):
    app_name: str = "My_app"
    admin_email: str = "admin@gmail.com"

# ✅ Fix: This should return an instance, not the class
def get_settings():
    return Settings()  # ← instantiate the class

@app.post("/signup")
def signup(user: UserSignup):
    return {"message": f"User {user.username} signed up successfully"}

@app.get("/settings")
def get_settings_endpoint(settings: Settings = Depends(get_settings)):
    return settings   