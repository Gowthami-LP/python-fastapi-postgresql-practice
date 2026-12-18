from fastapi import FastAPI
from app.routes.employee_routes import router as employee_router

app = FastAPI(
    title="Python + FastAPI + PostgreSQL SQL Practice",
    version="1.0.0",
    description="Practise SQL through Python scripts and REST APIs.",
)


@app.get("/", tags=["Health"])
def home():
    return {"message": "API is running", "status": "ok"}


app.include_router(employee_router)
