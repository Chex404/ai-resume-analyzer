from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import analyze

app = FastAPI(title="AI Resume Analyzer API")

origins = [
    "http://localhost",
    "http://localhost:3000",  # Default port for React development server
    "http://localhost:5173",  # Default port for Vite development server 
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(analyze.router)


@app.get("/")
def read_root():
    """to confirm api is running"""
    return {"message": "Welcome to AI Resume Analyzer API!"}