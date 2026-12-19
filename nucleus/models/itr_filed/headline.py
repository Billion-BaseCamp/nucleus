"""ITD filed ITR headline: identity + Part B / ITR-1 totals."""

from __future__ import annotations

from datetime import date
from decimal import Decimal
from typing import Optional

from sqlalchemy import Date, String, UniqueConstraint, text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from nucleus.db.database import Base
from nucleus.models.itr_filed.mixin import MONEY, FiledFactMixin


class ITRFiledHeadline(Base, FiledFactMixin):
    """Personal identity + Part B / ITR-1 totals. One row per filed year."""

    __tablename__ = "itr_filed_headline"
    __table_args__ = (
        UniqueConstraint(
            "filed_year_summary_id",
            name="uq_itr_filed_headline_summary",
        ),
    )

    first_name: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    middle_name: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    last_name: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    pan: Mapped[Optional[str]] = mapped_column(String(10), nullable=True, index=True)
    dob: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    status: Mapped[Optional[str]] = mapped_column(String(5), nullable=True)
    aadhaar_last4: Mapped[Optional[str]] = mapped_column(String(4), nullable=True)

    residence_no: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    residence_name: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    road_or_street: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    locality: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    city: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    state_code: Mapped[Optional[str]] = mapped_column(String(5), nullable=True)
    country_code: Mapped[Optional[str]] = mapped_column(String(5), nullable=True)
    pin_code: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)
    zip_code: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    mobile: Mapped[Optional[str]] = mapped_column(String(15), nullable=True)
    email: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)

    residential_status: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)
    conditions_res_status: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)
    return_file_sec: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)
    opt_out_new_tax_regime: Mapped[Optional[str]] = mapped_column(String(5), nullable=True)
    asset_out_india_flag: Mapped[Optional[str]] = mapped_column(String(5), nullable=True)

    salary_income: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    hp_income: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    bp_income: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    total_stcg: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    total_ltcg: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    total_cg: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    os_income: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    gross_total_income: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    total_income: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    via_deductions: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    special_rate_income: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    tax_at_normal_rates: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    tax_at_special_rates: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    rebate_87a: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    surcharge: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    cess: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    gross_tax: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    net_tax_liability: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    interest_234a: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    interest_234b: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    interest_234c: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    fee_234f: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    advance_tax_total: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    tds_total: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    tcs_total: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    self_assessment_tax: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    total_taxes_paid: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    refund_due: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    bal_tax_payable: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)

    verification_json: Mapped[dict] = mapped_column(
        JSONB, nullable=False, server_default=text("'{}'::jsonb")
    )
    refund_banks_json: Mapped[list] = mapped_column(
        JSONB, nullable=False, server_default=text("'[]'::jsonb")
    )
    filing_flags_json: Mapped[dict] = mapped_column(
        JSONB, nullable=False, server_default=text("'{}'::jsonb")
    )
