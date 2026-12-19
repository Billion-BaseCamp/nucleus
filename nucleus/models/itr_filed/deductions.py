"""ITD filed ITR Chapter VI-A deductions."""

from __future__ import annotations

from decimal import Decimal
from typing import Optional

from sqlalchemy import String, text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from nucleus.db.database import Base
from nucleus.models.itr_filed.mixin import MONEY, FiledFactMixin


class ITRFiledDeduction(Base, FiledFactMixin):
    __tablename__ = "itr_filed_deductions"

    section_code: Mapped[str] = mapped_column(String(20), nullable=False)
    amount_claimed: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    amount_eligible: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    details: Mapped[dict] = mapped_column(
        JSONB, nullable=False, server_default=text("'{}'::jsonb")
    )
