"""ITD filed ITR Schedule AL."""

from __future__ import annotations

from decimal import Decimal
from typing import Optional

from sqlalchemy import String
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from nucleus.db.database import Base
from nucleus.models.itr_filed.mixin import MONEY, FiledFactMixin


class ITRFiledALAsset(Base, FiledFactMixin):
    __tablename__ = "itr_filed_al_assets"

    asset_kind: Mapped[Optional[str]] = mapped_column(String(32), nullable=True)
    description: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    amount: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    movable_bucket: Mapped[Optional[str]] = mapped_column(String(32), nullable=True)
    address_json: Mapped[Optional[dict]] = mapped_column(JSONB, nullable=True)
