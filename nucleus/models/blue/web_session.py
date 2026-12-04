"""Pointer from an advisor to their web chat session.

The message text lives in the at-copilot web session store. This row only
remembers which session that is, so the web transcript stays separate from
the Teams Hermes session.
"""

from __future__ import annotations

from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import DateTime, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func
from sqlalchemy.types import UUID as SQLUUID

from nucleus.db.database import Base


class BlueWebSession(Base):
    """One active web chat per advisor. Not a Teams conversation."""

    __tablename__ = "blue_web_sessions"
    __table_args__ = (
        UniqueConstraint("advisor_id", name="uq_blue_web_sessions_advisor"),
    )

    id: Mapped[UUID] = mapped_column(SQLUUID(as_uuid=True), primary_key=True, default=uuid4)
    advisor_id: Mapped[UUID] = mapped_column(
        SQLUUID(as_uuid=True), ForeignKey("advisors.id", ondelete="CASCADE"), nullable=False
    )
    # Id of the session in the at-copilot web chat store. Not a Teams session id.
    session_id: Mapped[str] = mapped_column(String(64), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), onupdate=func.now(), nullable=True)
