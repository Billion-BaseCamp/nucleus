"""ITD filed ITR Schedule OS lines."""

from __future__ import annotations

from decimal import Decimal
from typing import Optional

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from nucleus.db.database import Base
from nucleus.models.itr_filed.mixin import MONEY, FiledFactMixin


class ITRFiledOSInterest(Base, FiledFactMixin):
    __tablename__ = "itr_filed_os_interest"

    interest_kind: Mapped[Optional[str]] = mapped_column(String(32), nullable=True)
    gross_amount: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    country_code: Mapped[Optional[str]] = mapped_column(String(5), nullable=True)
    description: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)


class ITRFiledOSDividend(Base, FiledFactMixin):
    __tablename__ = "itr_filed_os_dividends"

    dividend_kind: Mapped[Optional[str]] = mapped_column(String(32), nullable=True)
    gross_amount: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    country_code: Mapped[Optional[str]] = mapped_column(String(5), nullable=True)


class ITRFiledOSOtherLine(Base, FiledFactMixin):
    __tablename__ = "itr_filed_os_other_lines"

    nature_code: Mapped[Optional[str]] = mapped_column(String(32), nullable=True)
    nature_desc: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    amount: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)


class ITRFiledOSDtaa(Base, FiledFactMixin):
    __tablename__ = "itr_filed_os_dtaa"

    country_code: Mapped[Optional[str]] = mapped_column(String(5), nullable=True)
    country_name: Mapped[Optional[str]] = mapped_column(String(55), nullable=True)
    nature_of_income: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    section_code: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    income_amount: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    tax_amount: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
