"""Current Jurisdiction Details for one client.

A later successful portal read replaces this row. A failed read does not.
The dashboard reads this row. It does not scan portal job history.
The job still keeps its own copy on ``portal_automation_jobs.result``.

Generate the table with Alembic autogenerate. Do not hand-write the migration.
"""

from __future__ import annotations

from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from sqlalchemy import DateTime, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func
from sqlalchemy.types import UUID as SQLUUID

from nucleus.db.database import Base


class ClientJurisdiction(Base):
    """Assessing officer last read from My Profile → Jurisdiction Details."""

    __tablename__ = "client_jurisdictions"
    __table_args__ = (
        UniqueConstraint("client_id", name="uq_client_jurisdictions_client"),
    )

    id: Mapped[UUID] = mapped_column(
        SQLUUID(as_uuid=True), primary_key=True, default=uuid4
    )
    client_id: Mapped[UUID] = mapped_column(
        SQLUUID(as_uuid=True),
        ForeignKey("clients.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    area_code: Mapped[Optional[str]] = mapped_column(String(32), nullable=True)
    ao_type: Mapped[Optional[str]] = mapped_column(String(32), nullable=True)
    ao_number: Mapped[Optional[str]] = mapped_column(String(32), nullable=True)
    range_code: Mapped[Optional[str]] = mapped_column(String(32), nullable=True)
    jurisdiction: Mapped[Optional[str]] = mapped_column(String(256), nullable=True)
    email_id: Mapped[Optional[str]] = mapped_column(String(256), nullable=True)
    building_name: Mapped[Optional[str]] = mapped_column(String(512), nullable=True)
    job_id: Mapped[Optional[UUID]] = mapped_column(
        SQLUUID(as_uuid=True),
        ForeignKey("portal_automation_jobs.id", ondelete="SET NULL"),
        nullable=True,
    )
    fetched_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True), onupdate=func.now(), nullable=True
    )
