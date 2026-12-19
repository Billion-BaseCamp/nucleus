"""ITD filed ITR Schedule EI exempt income."""

from __future__ import annotations

from decimal import Decimal
from typing import Optional

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from nucleus.db.database import Base
from nucleus.models.itr_filed.mixin import MONEY, FiledFactMixin


class ITRFiledEIExempt(Base, FiledFactMixin):
    __tablename__ = "itr_filed_ei_exempt"

    exempt_kind: Mapped[Optional[str]] = mapped_column(String(32), nullable=True)
    description: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    amount: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
