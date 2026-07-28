"""
====================================================
FastAPI Main Application
AI Healthcare App
Author : Mohammad Huzaifa Ansari
====================================================
"""
from app.exceptions import custom_exception_handler
from fastapi import FastAPI
from app.routes import router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="AI Healthcare Disease Prediction API",
    description="Predict diseases using Machine Learning",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_exception_handler(
    Exception,
    custom_exception_handler
)

app.include_router(router)

@app.get("/")

def home():
    return {
        "message": "Welcome to AI Healthcare API 🚀",
        "status": "Running Successfully"
    }

