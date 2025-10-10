from fastapi import FastAPI
from backend import config
import os
from backend.routes.script import router as script_router
 
app = FastAPI(
    title= "Video Script Generator",
    description= "An API to generate Youtube-style video scripts",
    version= "0.1.0",
)

@app.get("/")
def root():
    return{"message": "Welcome to Script Generator"}

app.include_router(script_router)
