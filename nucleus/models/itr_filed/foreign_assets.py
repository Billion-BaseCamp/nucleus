"""ITD filed ITR Schedule FA A1–G."""

from __future__ import annotations

from datetime import date
from decimal import Decimal
from typing import Optional

from sqlalchemy import Date, String
from sqlalchemy.orm import Mapped, mapped_column

from nucleus.db.database import Base
from nucleus.models.itr_filed.mixin import MONEY, FiledFactMixin


class ITRFiledFABankAccount(Base, FiledFactMixin):
    """Schedule FA A1."""

    __tablename__ = "itr_filed_fa_bank_accounts"

    country_name: Mapped[Optional[str]] = mapped_column(String(55), nullable=True)
    country_code: Mapped[Optional[str]] = mapped_column(String(5), nullable=True, index=True)
    bank_name: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    address: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    zip_code: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    account_number: Mapped[Optional[str]] = mapped_column(String(34), nullable=True)
    owner_status: Mapped[Optional[str]] = mapped_column(String(30), nullable=True)
    open_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    peak_balance: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    closing_balance: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    interest_accrued: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)


class ITRFiledFACustodialAccount(Base, FiledFactMixin):
    """Schedule FA A2."""

    __tablename__ = "itr_filed_fa_custodial_accounts"

    country_name: Mapped[Optional[str]] = mapped_column(String(55), nullable=True)
    country_code: Mapped[Optional[str]] = mapped_column(String(5), nullable=True, index=True)
    institution_name: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    address: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    zip_code: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    account_number: Mapped[Optional[str]] = mapped_column(String(34), nullable=True)
    status: Mapped[Optional[str]] = mapped_column(String(30), nullable=True)
    open_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    peak_balance: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    closing_balance: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    gross_amt_paid: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    nature_of_amount: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)


class ITRFiledFAEquityDebt(Base, FiledFactMixin):
    """Schedule FA A3."""

    __tablename__ = "itr_filed_fa_equity_debt"

    country_name: Mapped[Optional[str]] = mapped_column(String(55), nullable=True)
    country_code: Mapped[Optional[str]] = mapped_column(String(5), nullable=True, index=True)
    entity_name: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    address: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    zip_code: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    nature_of_entity: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    date_acquired: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    initial_value: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    peak_value: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    closing_value: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    gross_amt_paid: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    gross_proceeds: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)


class ITRFiledFACashValueInsurance(Base, FiledFactMixin):
    """Schedule FA A4."""

    __tablename__ = "itr_filed_fa_cash_value_insurance"

    country_name: Mapped[Optional[str]] = mapped_column(String(55), nullable=True)
    country_code: Mapped[Optional[str]] = mapped_column(String(5), nullable=True, index=True)
    institution_name: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    address: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    zip_code: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    contract_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    cash_value: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    gross_amt_paid: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)


class ITRFiledFAFinancialInterest(Base, FiledFactMixin):
    """Schedule FA B."""

    __tablename__ = "itr_filed_fa_financial_interests"

    country_name: Mapped[Optional[str]] = mapped_column(String(55), nullable=True)
    country_code: Mapped[Optional[str]] = mapped_column(String(5), nullable=True, index=True)
    zip_code: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    nature_of_entity: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    entity_name: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    address: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    nature_of_interest: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    date_held: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    total_investment: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    income_from_interest: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    nature_of_inc: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    tax_amt: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    tax_sch: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)


class ITRFiledFAImmovableProperty(Base, FiledFactMixin):
    """Schedule FA C."""

    __tablename__ = "itr_filed_fa_immovable_properties"

    country_name: Mapped[Optional[str]] = mapped_column(String(55), nullable=True)
    country_code: Mapped[Optional[str]] = mapped_column(String(5), nullable=True, index=True)
    zip_code: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    address: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    ownership: Mapped[Optional[str]] = mapped_column(String(30), nullable=True)
    date_acq: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    total_investment: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    income_from_property: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    nature_of_inc: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    tax_amt: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    tax_sch: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)


class ITRFiledFAOtherAsset(Base, FiledFactMixin):
    """Schedule FA D."""

    __tablename__ = "itr_filed_fa_other_assets"

    country_name: Mapped[Optional[str]] = mapped_column(String(55), nullable=True)
    country_code: Mapped[Optional[str]] = mapped_column(String(5), nullable=True, index=True)
    zip_code: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    nature_of_asset: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    ownership: Mapped[Optional[str]] = mapped_column(String(30), nullable=True)
    date_acq: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    total_investment: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    income: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    nature_of_inc: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    tax_amt: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    tax_sch: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)


class ITRFiledFASigningAuthority(Base, FiledFactMixin):
    """Schedule FA E."""

    __tablename__ = "itr_filed_fa_signing_authorities"

    institution_name: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    address: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    country_name: Mapped[Optional[str]] = mapped_column(String(55), nullable=True)
    country_code: Mapped[Optional[str]] = mapped_column(String(5), nullable=True, index=True)
    zip_code: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    name_in_account: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    account_number: Mapped[Optional[str]] = mapped_column(String(34), nullable=True)
    peak_balance: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    income_flag: Mapped[Optional[str]] = mapped_column(String(5), nullable=True)
    income_accrued: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    income_offered_amt: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    income_offered_sch: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)


class ITRFiledFAForeignTrust(Base, FiledFactMixin):
    """Schedule FA F."""

    __tablename__ = "itr_filed_fa_foreign_trusts"

    country_name: Mapped[Optional[str]] = mapped_column(String(55), nullable=True)
    country_code: Mapped[Optional[str]] = mapped_column(String(5), nullable=True, index=True)
    zip_code: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    trust_name: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    trust_address: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    other_trustees: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    settlor: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    beneficiaries: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    date_held: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    income_flag: Mapped[Optional[str]] = mapped_column(String(5), nullable=True)
    income_from_trust: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    income_offered_amt: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    income_offered_sch: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)


class ITRFiledFAOtherForeignIncome(Base, FiledFactMixin):
    """Schedule FA G."""

    __tablename__ = "itr_filed_fa_other_foreign_income"

    country_name: Mapped[Optional[str]] = mapped_column(String(55), nullable=True)
    country_code: Mapped[Optional[str]] = mapped_column(String(5), nullable=True, index=True)
    zip_code: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    person_name: Mapped[Optional[str]] = mapped_column(String(125), nullable=True)
    person_address: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    income_derived: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    nature_of_inc: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    tax_flag: Mapped[Optional[str]] = mapped_column(String(5), nullable=True)
    income_offered_amt: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    income_offered_sch: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
