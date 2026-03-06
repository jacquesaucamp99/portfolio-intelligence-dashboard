# This is the main entry point for the Portfolio Intelligence Dashboard API. 
# It sets up the FastAPI application, defines health check endpoints, and includes the API routers
# for managing benchmarks. The health check endpoints allow you to verify that the API is running and 
# that the database connection is working properly.

# Can be accessed at http://localhost:8000/ after running the application with `uvicorn main:app --reload` from the command line.

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from app.db.session import engine

from app.api.benchmarks import router as benchmarks_router

app = FastAPI(title="Portfolio Intelligence Dashboard API")

# Configure CORS middleware to allow requests from the frontend development server running on localhost:5173.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(benchmarks_router)

# Health check endpoint to verify that the API is running and responsive.
@app.get("/health")
def health_check():
    return {"status": "ok"}

# This endpoint checks the database connection by executing a simple query. 
# If the query succeeds, it returns a status of "ok" and confirms that the database is connected. 
# If there is an issue with the database connection, it will raise an error.
@app.get("/health/db")
def health_db():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    return {"status": "ok", "database": "connected"}