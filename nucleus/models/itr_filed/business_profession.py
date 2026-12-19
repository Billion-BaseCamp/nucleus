"""ITD filed ITR Schedule BP / presumptive totals."""

from __future__ import annotations

from decimal import Decimal
from typing import Optional

from sqlalchemy import Boolean, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from nucleus.db.database import Base
from nucleus.models.itr_filed.mixin import MONEY, FiledFactMixin


class ITRFiledBPSummary(Base, FiledFactMixin):
    """Business / presumptive totals. One row when BP is present."""

    __tablename__ = "itr_filed_bp_summary"
    __table_args__ = (
        UniqueConstraint(
            "filed_year_summary_id",
            name="uq_itr_filed_bp_summary_summary",
        ),
    )

    has_44ad: Mapped[Optional[bool]] = mapped_column(Boolean, nullable=True)
    income_44ad: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    has_44ada: Mapped[Optional[bool]] = mapped_column(Boolean, nullable=True)
    income_44ada: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    has_44ae: Mapped[Optional[bool]] = mapped_column(Boolean, nullable=True)
    income_44ae: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    normal_business_income: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    presumptive_total: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
