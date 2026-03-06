import uuid
from datetime import datetime
from typing import Optional
from sqlalchemy import DateTime, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base

# This class defines the Benchmark model, which represents a benchmark in the database.
# It inherits from the Base class, which is a declarative base for SQLAlchemy models.
# The Benchmark model has the following fields:
# - id: A unique identifier for the benchmark, generated as a UUID.
# - code: The code of the benchmark, which is a required string field with a maximum length of 20 characters and must be unique.
# - name: The name of the benchmark, which is a required string field with a maximum length of 255 characters.
# - description: An optional description of the benchmark, which is a string field with a maximum length of 500 characters.
# - created_at: The timestamp when the benchmark was created, which is a required datetime field with a default value of the current UTC time.
class Benchmark(Base):
    __tablename__ = "benchmarks"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    code: Mapped[str] = mapped_column(String(20), nullable=False, unique=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, default=datetime.utcnow)