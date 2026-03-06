# This module defines the API endpoints for managing benchmarks in the application. 
# It includes a single endpoint to list all benchmarks, which retrieves benchmark data
# from the database and returns it in a structured format. 
# The endpoint is defined using FastAPI and interacts with the database using SQLAlchemy.

from fastapi import APIRouter
from sqlalchemy import select

from app.db.session import SessionLocal
from app.models.benchmark import Benchmark

router = APIRouter(prefix="/benchmarks", tags=["benchmarks"])


@router.get("")
def list_benchmarks():
    with SessionLocal() as session:
        benchmarks = session.execute(select(Benchmark).order_by(Benchmark.code)).scalars().all()

    return [
        {
            "id": str(b.id),
            "code": b.code,
            "name": b.name,
            "description": b.description,
        }
        for b in benchmarks
    ]