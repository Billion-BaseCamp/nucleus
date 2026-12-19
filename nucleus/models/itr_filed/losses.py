"""ITD filed ITR CFL / CYLA / BFLA loss set-off rows."""

from __future__ import annotations

from decimal import Decimal
from typing import Optional

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from nucleus.db.database import Base
from nucleus.models.itr_filed.mixin import MONEY, FiledFactMixin


class ITRFiledLossSetoff(Base, FiledFactMixin):
    __tablename__ = "itr_filed_loss_setoff"

    schedule_code: Mapped[str] = mapped_column(String(10), nullable=False)
    loss_year_label: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    head_or_bucket: Mapped[Optional[str]] = mapped_column(String(32), nullable=True)
    amount_brought_fwd: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    amount_set_off: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    amount_remaining: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    amount_cf_next: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
