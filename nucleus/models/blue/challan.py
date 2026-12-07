"""The challan that marks a quarter paid.

An email attachment and an advisor upload land here as the same row. The quarter
stays unpaid until the advisor records it.
"""

from __future__ import annotations

from datetime import date, datetime
from typing import Optional
from uuid import UUID, uuid4

from sqlalchemy import CheckConstraint, Date, DateTime, ForeignKey, Index, Numeric, String, text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func
from sqlalchemy.types import UUID as SQLUUID

from nucleus.db.database import Base
from nucleus.models.blue.constants import BLUE_CHALLAN_SOURCES, BLUE_CHALLAN_STATUSES, check_in


class BlueChallan(Base):
    """One advance-tax challan for one client and one quarter."""

    __tablename__ = "blue_challans"
    __table_args__ = (
        CheckConstraint(check_in("source", BLUE_CHALLAN_SOURCES), name="ck_blue_challans_source"),
        CheckConstraint(check_in("status", BLUE_CHALLAN_STATUSES), name="ck_blue_challans_status"),
        Index("uq_blue_challans_quarter", "quarter_id", unique=True),
        Index("ix_blue_challans_client", "client_id"),
    )

    id: Mapped[UUID] = mapped_column(SQLUUID(as_uuid=True), primary_key=True, default=uuid4)
    client_id: Mapped[UUID] = mapped_column(
        SQLUUID(as_uuid=True), ForeignKey("clients.id", ondelete="CASCADE"), nullable=False
    )
    quarter_id: Mapped[UUID] = mapped_column(
        SQLUUID(as_uuid=True), ForeignKey("quarters.id", ondelete="CASCADE"), nullable=False
    )
    # Set when the file arrived on a client email. Empty for an advisor upload.
    intake_document_id: Mapped[Optional[UUID]] = mapped_column(
        SQLUUID(as_uuid=True), ForeignKey("blue_intake_documents.id", ondelete="SET NULL"), nullable=True
    )
    source: Mapped[str] = mapped_column(String(16), nullable=False)
    status: Mapped[str] = mapped_column(String(16), nullable=False, default="parsed")
    bucket: Mapped[str] = mapped_column(String(255), nullable=False)
    s3_key: Mapped[str] = mapped_column(String(1024), nullable=False)
    filename: Mapped[str] = mapped_column(String(512), nullable=False)

    amount: Mapped[Optional[float]] = mapped_column(Numeric(20, 2), nullable=True)
    tax_year: Mapped[Optional[str]] = mapped_column(String(9), nullable=True)
    pan: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)
    paid_on: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    major_head: Mapped[Optional[str]] = mapped_column(String(8), nullable=True)
    minor_head: Mapped[Optional[str]] = mapped_column(String(8), nullable=True)
    bsr: Mapped[Optional[str]] = mapped_column(String(7), nullable=True)
    challan_no: Mapped[Optional[str]] = mapped_column(String(8), nullable=True)
    cin: Mapped[Optional[str]] = mapped_column(String(32), nullable=True)
    # [{name, ok, detail}] from the last parse or the advisor's edits.
    checks: Mapped[list] = mapped_column(JSONB, nullable=False, default=list, server_default=text("'[]'::jsonb"))

    recorded_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    recorded_by: Mapped[Optional[UUID]] = mapped_column(
        SQLUUID(as_uuid=True), ForeignKey("advisors.id", ondelete="SET NULL"), nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), onupdate=func.now(), nullable=True)
