"""ITD filed ITR Schedule ESOP."""

from __future__ import annotations

from decimal import Decimal
from typing import Optional

from sqlalchemy import String, text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from nucleus.db.database import Base
from nucleus.models.itr_filed.mixin import MONEY, FiledFactMixin


class ITRFiledESOP(Base, FiledFactMixin):
    __tablename__ = "itr_filed_esop"

    pan_of_startup: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)
    dpiit_reg_no: Mapped[Optional[str]] = mapped_column(String(30), nullable=True)
    tax_year_label: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)
    tax_attributed_amt: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    year_blocks: Mapped[dict] = mapped_column(
        JSONB, nullable=False, server_default=text("'{}'::jsonb")
    )
