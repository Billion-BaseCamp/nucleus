"""Foreign assets (Schedule FA) collected by BLUE for one calendar year.

Each season BLUE builds every client's account list from last year's filed Schedule FA
(itr_filed_fa_*), mails the household for statements, reads them, converts figures to rupees,
and the RM approves each account. When a person is marked ready and the client confirms, the
accounts are imported into the return's itr_fa_* tables.

Residency, scope, the 1–5 step, households and dashboard chips are derived when read
(residency comes from itr_step2_residency), so they are not stored here.

Generate the tables with Alembic autogenerate. Do not hand-write the migration.
"""

from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import Optional
from uuid import UUID, uuid4

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    Numeric,
    SmallInteger,
    String,
    Text,
    UniqueConstraint,
    text,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func
from sqlalchemy.types import UUID as SQLUUID

from nucleus.db.database import Base
from nucleus.models.blue.constants import (
    BLUE_FA_ACCOUNT_STATUSES,
    BLUE_FA_ISSUE_CODES,
    BLUE_FA_NAME_STATUSES,
    check_in,
)


class BlueFaAccount(Base):
    """One foreign account or asset for one holder in one calendar year. A joint account has a row per holder."""

    __tablename__ = "blue_fa_accounts"
    __table_args__ = (
        CheckConstraint("fa_table BETWEEN 1 AND 10", name="ck_blue_fa_accounts_fa_table"),
        CheckConstraint(check_in("status", BLUE_FA_ACCOUNT_STATUSES), name="ck_blue_fa_accounts_status"),
        CheckConstraint(check_in("name_status", BLUE_FA_NAME_STATUSES), name="ck_blue_fa_accounts_name_status"),
        CheckConstraint(
            "issue_code IS NULL OR " + check_in("issue_code", BLUE_FA_ISSUE_CODES),
            name="ck_blue_fa_accounts_issue_code",
        ),
        CheckConstraint("status <> 'issue' OR issue_code IS NOT NULL", name="ck_blue_fa_accounts_issue_needs_code"),
        CheckConstraint(
            "share_pct IS NULL OR (share_pct > 0 AND share_pct <= 100)", name="ck_blue_fa_accounts_share_pct"
        ),
        Index("ix_blue_fa_accounts_client_year", "client_id", "calendar_year"),
        Index("ix_blue_fa_accounts_year_status", "calendar_year", "status"),
        Index("ix_blue_fa_accounts_joint_key", "joint_key"),
        # Rebuilding the list must not duplicate a filed row.
        Index(
            "uq_blue_fa_accounts_prev_ref",
            "client_id",
            "calendar_year",
            "prev_ref",
            unique=True,
            postgresql_where=text("prev_ref IS NOT NULL"),
        ),
    )

    id: Mapped[UUID] = mapped_column(SQLUUID(as_uuid=True), primary_key=True, default=uuid4)
    client_id: Mapped[UUID] = mapped_column(
        SQLUUID(as_uuid=True), ForeignKey("clients.id", ondelete="CASCADE"), nullable=False
    )
    calendar_year: Mapped[int] = mapped_column(Integer, nullable=False)
    # Last year's filed row, "<itr_filed_fa_* table>:<id>". NULL for an account first seen this year.
    prev_ref: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    fa_table: Mapped[int] = mapped_column(SmallInteger, nullable=False)
    # ITR identity fields for fa_table: institution or entity name, address, ZIP, country name and code,
    # full account number, open or acquisition date, owner status, nature of entity.
    details: Mapped[dict] = mapped_column(JSONB, nullable=False, default=dict, server_default=text("'{}'::jsonb"))
    currency: Mapped[Optional[str]] = mapped_column(String(3), nullable=True)
    holds: Mapped[Optional[str]] = mapped_column(Text, nullable=True)  # e.g. "Google RSUs"
    # As filed last year, before BLUE cleaned the name.
    raw_name: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    raw_account_number: Mapped[Optional[str]] = mapped_column(String(34), nullable=True)
    name_status: Mapped[str] = mapped_column(String(16), nullable=False, default="confirmed")
    name_reason: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    share_pct: Mapped[Optional[Decimal]] = mapped_column(Numeric(5, 2), nullable=True)
    # Same value on every holder's row of one joint account.
    joint_key: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
    status: Mapped[str] = mapped_column(String(24), nullable=False, default="scheduled")
    issue_code: Mapped[Optional[str]] = mapped_column(String(16), nullable=True)
    issue_note: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    # blue_intake_documents ids the figures came from.
    document_ids: Mapped[list] = mapped_column(
        JSONB, nullable=False, default=list, server_default=text("'[]'::jsonb")
    )
    blue_note: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    # Per figure key (peak, close, income, proceeds, initial): {"amount", "date", "rate", "rate_month",
    # "inr", "source", "correction": {"inr", "reason", "advisor_id", "at"}}. Foreign amounts are not
    # overwritten; a correction sits next to the value as read.
    figures: Mapped[dict] = mapped_column(JSONB, nullable=False, default=dict, server_default=text("'{}'::jsonb"))
    approved_by_advisor_id: Mapped[Optional[UUID]] = mapped_column(
        SQLUUID(as_uuid=True), ForeignKey("advisors.id", ondelete="SET NULL"), nullable=True
    )
    approved_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), onupdate=func.now(), nullable=True)


class BlueFaPersonYear(Base):
    """RM decisions and progress for one person in one calendar year: make applicable, ready, summary, confirmation."""

    __tablename__ = "blue_fa_person_years"
    __table_args__ = (
        UniqueConstraint("client_id", "calendar_year", name="uq_blue_fa_person_years_client_year"),
        Index("ix_blue_fa_person_years_year", "calendar_year"),
    )

    id: Mapped[UUID] = mapped_column(SQLUUID(as_uuid=True), primary_key=True, default=uuid4)
    client_id: Mapped[UUID] = mapped_column(
        SQLUUID(as_uuid=True), ForeignKey("clients.id", ondelete="CASCADE"), nullable=False
    )
    calendar_year: Mapped[int] = mapped_column(Integer, nullable=False)
    # The FY whose return this calendar year goes into (CY 2026 → FY 2026-27). Set once financial_years has it.
    financial_year_id: Mapped[Optional[UUID]] = mapped_column(
        SQLUUID(as_uuid=True), ForeignKey("financial_years.id", ondelete="SET NULL"), nullable=True, index=True
    )
    # RM "Make applicable" overrides a residency that would put the person out of scope.
    forced_applicable: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=False, server_default=text("false")
    )
    forced_by_advisor_id: Mapped[Optional[UUID]] = mapped_column(
        SQLUUID(as_uuid=True), ForeignKey("advisors.id", ondelete="SET NULL"), nullable=True
    )
    forced_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    # Manual reasons only, e.g. "Client confirmed nothing abroad". Residency reasons are derived.
    na_reason: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    # Why a person with no accounts gets the general ask, e.g. "RSU vesting in salary".
    signal: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    ready_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    ready_by_advisor_id: Mapped[Optional[UUID]] = mapped_column(
        SQLUUID(as_uuid=True), ForeignKey("advisors.id", ondelete="SET NULL"), nullable=True
    )
    # Goes up on every re-ready after a reopen; the return import records the version it took.
    ready_version: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    summary_sent_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    confirmed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), onupdate=func.now(), nullable=True)
