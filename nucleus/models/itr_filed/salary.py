"""ITD filed ITR Schedule S / TDS-on-salary employers."""

from __future__ import annotations

from decimal import Decimal
from typing import Optional

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from nucleus.db.database import Base
from nucleus.models.itr_filed.mixin import MONEY, FiledFactMixin


class ITRFiledSalaryEmployer(Base, FiledFactMixin):
    """One salary employer / TDS-on-salary row."""

    __tablename__ = "itr_filed_salary_employers"

    employer_name: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    nature_of_employment: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)
    tan: Mapped[Optional[str]] = mapped_column(String(10), nullable=True, index=True)
    addr_detail: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    city: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    state_code: Mapped[Optional[str]] = mapped_column(String(5), nullable=True)
    pin_code: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)
    gross_salary: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    salary: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    value_of_perquisites: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    profits_in_lieu: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    tds_on_salary: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
