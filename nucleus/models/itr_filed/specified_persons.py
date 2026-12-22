"""ITD filed ITR Schedule SPI specified persons."""

from __future__ import annotations

from decimal import Decimal
from typing import Optional

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from nucleus.db.database import Base
from nucleus.models.itr_filed.mixin import MONEY, FiledFactMixin


class ITRFiledSPI(Base, FiledFactMixin):
    __tablename__ = "itr_filed_spi"

    specified_person_name: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    pan: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)
    aadhaar: Mapped[Optional[str]] = mapped_column(String(12), nullable=True)
    relationship: Mapped[Optional[str]] = mapped_column(String(30), nullable=True)
    amount_included: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    head_income_included: Mapped[Optional[str]] = mapped_column(String(32), nullable=True)
