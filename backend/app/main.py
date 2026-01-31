from fastapi import FastAPI
from backend.app.database import engine, Base
from backend.app.models import student, course, career
from backend.app.routes import student_routes, assessment_routes

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Academic and Career Decision System", version="1.0.0")

app.include_router(student_routes.router)
app.include_router(assessment_routes.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Academic and Career Decision System API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
