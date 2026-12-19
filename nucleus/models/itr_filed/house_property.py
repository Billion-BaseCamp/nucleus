"""ITD filed ITR Schedule HP."""

from __future__ import annotations

from decimal import Decimal
from typing import Optional

from sqlalchemy import Integer, String, text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from nucleus.db.database import Base
from nucleus.models.itr_filed.mixin import MONEY, PCT, FiledFactMixin


class ITRFiledHPProperty(Base, FiledFactMixin):
    """One house property."""

    __tablename__ = "itr_filed_hp_properties"

    hp_sno: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    if_let_out: Mapped[Optional[str]] = mapped_column(String(5), nullable=True)
    addr_detail: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    city: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    state_code: Mapped[Optional[str]] = mapped_column(String(5), nullable=True)
    pin_code: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)
    zip_code: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    assessee_share_pct: Mapped[Optional[Decimal]] = mapped_column(PCT, nullable=True)
    co_owned_flag: Mapped[Optional[str]] = mapped_column(String(5), nullable=True)
    annual_letable_value: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    rent_received: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    municipal_taxes: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    standard_deduction: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    interest_housing_loan: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    income_of_hp: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    tenants_json: Mapped[list] = mapped_column(
        JSONB, nullable=False, server_default=text("'[]'::jsonb")
    )
    co_owners_json: Mapped[list] = mapped_column(
        JSONB, nullable=False, server_default=text("'[]'::jsonb")
    )
