"""ITD filed ITR Schedule CG rate buckets. 112A / VDA lines stay in S3."""

from __future__ import annotations

from decimal import Decimal
from typing import Optional

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from nucleus.db.database import Base
from nucleus.models.itr_filed.mixin import MONEY, FiledFactMixin


class ITRFiledCGBucket(Base, FiledFactMixin):
    """One CG rate bucket. 112A / VDA line detail stays in S3."""

    __tablename__ = "itr_filed_cg_buckets"

    bucket_code: Mapped[str] = mapped_column(String(20), nullable=False)
    income_amount: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    tax_amount: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
