from typing import Any, Dict, Optional

from sqlalchemy import Boolean, DateTime, Float, ForeignKey, UUID as SQLUUID, text
from sqlalchemy.dialects.postgresql import JSONB
from uuid import UUID, uuid4
from typing import List
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.sql import func
from datetime import datetime
from nucleus.db.database import Base


class OtherIncome(Base):
    __tablename__ = "other_income"
    id: Mapped[UUID] = mapped_column(
        SQLUUID(as_uuid=True), primary_key=True, default=uuid4, index=True
    )

    # Foreign keys
    quarter_id: Mapped[UUID] = mapped_column(
        SQLUUID(as_uuid=True), ForeignKey("quarters.id", ondelete="CASCADE"), nullable=False
    )
    client_id: Mapped[UUID] = mapped_column(
        SQLUUID(as_uuid=True), ForeignKey("clients.id"), nullable=False
    )

    income_44ad: Mapped[float] = mapped_column(Float, default=0.0)
    income_44ada: Mapped[float] = mapped_column(Float, default=0.0)
    # Taxable percent of the gross. Null means the statutory rate: 6 for 44AD, 50 for 44ADA.
    rate_44ad: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    rate_44ada: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    consultancy_income: Mapped[float] = mapped_column(Float, default=0.0)
    consultancy_income_tds: Mapped[float] = mapped_column(Float, default=0.0)
    proceeds_insuarance_endowment: Mapped[float] = mapped_column(Float, default=0.0)
    proceeds_insuarance_endowment_tds: Mapped[float] = mapped_column(Float, default=0.0)
    taxable_proceeds_pfwithdrawal: Mapped[float] = mapped_column(Float,default=0.0)
    taxable_proceeds_pfwithdrawal_tds: Mapped[float] = mapped_column(Float,default=0.0)
    property_sale_tds: Mapped[float] = mapped_column(Float, default=0.0)
    additional_foreign_tax_credits: Mapped[float] = mapped_column(Float, default=0.0)
    employer_withheld_taxes: Mapped[float] = mapped_column(Float, default=0.0)
    tcs_on_remittance: Mapped[float] = mapped_column(Float, default=0.0)
    tcs_on_purchase_of_car: Mapped[float] = mapped_column(Float, default=0.0)
    tds_on_investments_goods_above_50L: Mapped[float] = mapped_column(Float, default=0.0)
    any_other_credits: Mapped[Float] = mapped_column(Float, default=0.0)
    tds_44ad: Mapped[float] = mapped_column(Float, default=0.0)
    tds_44ada: Mapped[float] = mapped_column(Float, default=0.0)
    any_other_income: Mapped[float] = mapped_column(Float, default=0.0)
    tcs_expected: Mapped[float] = mapped_column(Float, default=0.0)
    tds_on_capital_gains: Mapped[float] = mapped_column(Float, default=0.0, nullable=True)
    additional_tcs_expected: Mapped[float] = mapped_column(Float, default=0.0, nullable=True)
    aif_expenses: Mapped[float] = mapped_column(Float, default=0.0, nullable=True)
    is_aif_expenses_from_json: Mapped[bool] = mapped_column(
        Boolean, default=False, nullable=False, server_default=text("false")
    )
    other_expenses: Mapped[float] = mapped_column(Float, default=0.0, nullable=True)
    # Field name → manual | json | blue | ais | tds26as | q2 | last_year | enter.
    field_sources: Mapped[Optional[Dict[str, Any]]] = mapped_column(JSONB, nullable=True)

    # Relationships
    quarter: Mapped["Quarter"] = relationship("Quarter", back_populates="other_income")
    client: Mapped["Client"] = relationship("Client", back_populates="other_income")
    other_income_accounts: Mapped[List["OtherIncomeAccounts"]] = relationship(
        "OtherIncomeAccounts",
        back_populates="other_income",
        cascade="all, delete-orphan",
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), onupdate=func.now(), nullable=True
    )
