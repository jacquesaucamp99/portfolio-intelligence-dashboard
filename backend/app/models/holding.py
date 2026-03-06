from typing import Optional
import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Numeric, String, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base

# This class defines the Holding model, which represents a holding in a portfolio in the database.
# It inherits from the Base class, which is a declarative base for SQLAlchemy models.
# The Holding model has the following fields:
# - id: A unique identifier for the holding, generated as a UUID.
# - portfolio_id: A foreign key that references the id of the Portfolio model, indicating which portfolio this holding belongs to.
# - ticker: The ticker symbol of the holding, which is a required string field with a maximum length of 20 characters.
# - quantity: The quantity of the holding, which is a required numeric field with a precision of 20 and a scale of 6.
# - average_cost: The average cost of the holding, which is an optional numeric field with a precision of 20 and a scale of 6.
# - created_at: The timestamp when the holding was created, which is a required datetime field with a default value of the current UTC time.
# - updated_at: The timestamp when the holding was last updated, which is a required datetime field with a default value of the current UTC time.
class Holding(Base):
    __tablename__ = "holdings"
    __table_args__ = (
        UniqueConstraint("portfolio_id", "ticker", name="uq_holdings_portfolio_ticker"),
    )

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    portfolio_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("portfolios.id"), nullable=False)
    ticker: Mapped[str] = mapped_column(String(20), nullable=False)
    quantity: Mapped[float] = mapped_column(Numeric(20, 6), nullable=False)
    average_cost: Mapped[Optional[float]] = mapped_column(Numeric(20, 6), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, default=datetime.utcnow)