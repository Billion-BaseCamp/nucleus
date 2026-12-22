"""One parsed Foreign Assets Information TSN row.

Hangs off ``client_foreign_asset_years``. Client and calendar year stay on
that header. A later download of the same year replaces these rows.

``-`` in the PDF is stored as NULL. ``0.00`` stays zero.

Generate the table with Alembic autogenerate. Do not hand-write the migration.
"""

from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import Optional
from uuid import UUID, uuid4

from sqlalchemy import DateTime, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func
from sqlalchemy.types import Numeric
from sqlalchemy.types import UUID as SQLUUID

from nucleus.db.database import Base

MONEY = Numeric(18, 2)


class ClientForeignAssetRow(Base):
    """One TSN / account / currency block from the FAI PDF."""

    __tablename__ = "client_foreign_asset_rows"
    __table_args__ = (
        UniqueConstraint(
            "foreign_asset_year_id",
            "tsn",
            name="uq_client_foreign_asset_rows_year_tsn",
        ),
    )

    id: Mapped[UUID] = mapped_column(
        SQLUUID(as_uuid=True), primary_key=True, default=uuid4
    )
    foreign_asset_year_id: Mapped[UUID] = mapped_column(
        SQLUUID(as_uuid=True),
        ForeignKey("client_foreign_asset_years.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    tsn: Mapped[str] = mapped_column(String(32), nullable=False)
    country_name: Mapped[Optional[str]] = mapped_column(String(55), nullable=True)
    institution_name: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    account_number: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
    currency_code: Mapped[Optional[str]] = mapped_column(String(3), nullable=True)
    dividend_fc: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    interest_fc: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    gross_proceeds_fc: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    other_payments_fc: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    dividend_inr: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    interest_inr: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    gross_proceeds_inr: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    other_payments_inr: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    account_balance_fc: Mapped[Optional[Decimal]] = mapped_column(MONEY, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), onupdate=func.now(), nullable=True
    )
