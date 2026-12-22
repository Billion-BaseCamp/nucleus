"""ITD filed ITR Schedule FSI and Schedule TR."""

from __future__ import annotations

from decimal import Decimal
from typing import Optional

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from nucleus.db.database import Base
from nucleus.models.itr_filed.mixin import MONEY, FiledFactMixin


class ITRFiledFSICountry(Base, FiledFactMixin):
    """Schedule FSI — one country. ``bp_*`` is ITR-3 only."""

    __tablename__ = "itr_filed_fsi_countries"

    country_name: Mapped[Optional[str]] = mapped_column(String(55), nullable=True)
    country_code: Mapped[Optional[str]] = mapped_column(String(5), nullable=True, index=True)
    tax_id_no: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)

    sal_income: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    sal_tax_paid_out: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    sal_tax_payable_ind: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    sal_relief: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    sal_dtaa_flag: Mapped[Optional[str]] = mapped_column(String(5), nullable=True)

    hp_income: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    hp_tax_paid_out: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    hp_tax_payable_ind: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    hp_relief: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)

    bp_income: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    bp_tax_paid_out: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    bp_tax_payable_ind: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    bp_relief: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)

    cg_income: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    cg_tax_paid_out: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    cg_tax_payable_ind: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    cg_relief: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)

    os_income: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    os_tax_paid_out: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    os_tax_payable_ind: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    os_relief: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)

    total_income: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    total_tax_paid_out: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    total_tax_payable_ind: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    total_relief: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)


class ITRFiledTRCountry(Base, FiledFactMixin):
    __tablename__ = "itr_filed_tr_countries"

    country_name: Mapped[Optional[str]] = mapped_column(String(55), nullable=True)
    country_code: Mapped[Optional[str]] = mapped_column(String(5), nullable=True, index=True)
    tax_id_no: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    tax_paid_outside_india: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    tax_relief_outside_india: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    relief_claimed_us_section: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)
