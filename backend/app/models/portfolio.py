import uuid
from datetime import datetime

from sqlalchemy import DateTime, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base

# This class defines the Portfolio model, which represents a portfolio in the database.
# It inherits from the Base class, which is a declarative base for SQLAlchemy models.
# The Portfolio model has the following fields:
# - id: A unique identifier for the portfolio, generated as a UUID.
# - name: The name of the portfolio, which is a required string field with a maximum length of 255 characters.
# - base_currency: The base currency of the portfolio, which is a required string field with a maximum length of 10 characters and a default value of "USD".
class Portfolio(Base):
    __tablename__ = "portfolios"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    base_currency: Mapped[str] = mapped_column(String(10), nullable=False, default="USD")
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, default=datetime.utcnow)