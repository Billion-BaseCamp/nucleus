"""ITD filed ITR Schedule SI special-rate income."""

from __future__ import annotations

from decimal import Decimal
from typing import Optional

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from nucleus.db.database import Base
from nucleus.models.itr_filed.mixin import MONEY, PCT, FiledFactMixin


class ITRFiledSISpecialRate(Base, FiledFactMixin):
    __tablename__ = "itr_filed_si_special_rates"

    sec_code: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    special_rate_percent: Mapped[Optional[Decimal]] = mapped_column(PCT, nullable=True)
    special_rate_income: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    special_rate_tax: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
