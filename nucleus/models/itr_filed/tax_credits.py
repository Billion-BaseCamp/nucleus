"""ITD filed ITR TDS / TCS and advance-tax challans."""

from __future__ import annotations

from datetime import date
from decimal import Decimal
from typing import Optional

from sqlalchemy import Date, String
from sqlalchemy.orm import Mapped, mapped_column

from nucleus.db.database import Base
from nucleus.models.itr_filed.mixin import MONEY, FiledFactMixin


class ITRFiledTaxDeducted(Base, FiledFactMixin):
    """TDS / TCS line. ``deduction_kind``: salary | non_salary | property | tcs."""

    __tablename__ = "itr_filed_tax_deducted"

    deduction_kind: Mapped[str] = mapped_column(String(20), nullable=False)
    tan: Mapped[Optional[str]] = mapped_column(String(10), nullable=True, index=True)
    deductor_name: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    section_code: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    income_charged: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    tax_deducted: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)


class ITRFiledAdvanceTax(Base, FiledFactMixin):
    __tablename__ = "itr_filed_advance_tax"

    bsr_code: Mapped[Optional[str]] = mapped_column(String(7), nullable=True)
    deposit_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    challan_serial: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)
    amount: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    payment_kind: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
