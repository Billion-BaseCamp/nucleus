from typing import Optional

from sqlalchemy import String, DateTime, ForeignKey, UUID as SQLUUID, Float
from nucleus.db.database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from uuid import UUID, uuid4
from sqlalchemy.sql import func
from datetime import datetime


class DividendAccounts(Base):

    __tablename__ = "dividend_accounts"

    id: Mapped[UUID] = mapped_column(SQLUUID(as_uuid=True), primary_key=True, default=uuid4, index=True)
    dividends_id: Mapped[UUID] = mapped_column(
        SQLUUID(as_uuid=True),
        ForeignKey("dividends.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    account_name: Mapped[str] = mapped_column(String, nullable=True)
    account_value: Mapped[float] = mapped_column(Float, nullable=True)
    ftc_amount: Mapped[float] = mapped_column(Float, nullable=True, default=0.0) #only for foreign dividends
    ftc_rate: Mapped[float] = mapped_column(Float, nullable=True, default=25) #only for foreign dividends
    tds_amount: Mapped[float] = mapped_column(Float, nullable=True, default=0.0) #only for Indian dividends
    tds_rate: Mapped[float] = mapped_column(Float, nullable=True, default=10) #only for Indian dividends

    # Foreign Dividends or Indian Dividends
    sub_category: Mapped[str] = mapped_column(String, nullable=False)
    numbers_source: Mapped[Optional[str]] = mapped_column(String(16), nullable=True)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), onupdate=func.now(), nullable=True)

    dividends: Mapped["Dividends"] = relationship(
        "Dividends", back_populates="dividend_accounts"
    )
