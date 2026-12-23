"""Allowed values for BLUE status columns.

Stored as plain strings with CHECK constraints (not native PG enums): adding a
value is a one-line constraint change instead of an ALTER TYPE, and
autogenerate handles CHECKs predictably.
"""


def check_in(column: str, values: tuple[str, ...]) -> str:
    """SQL for ``column IN (...)`` used by CheckConstraint."""
    quoted = ", ".join(f"'{v}'" for v in values)
    return f"{column} IN ({quoted})"


BLUE_DOCUMENT_TYPES = (
    "form16",
    "itcs",
    "fnf",
    "payslip",
    "capital_gains_statement",
    "ais",
    "form26as",
    "interest_certificate",
    "rent_receipt",
    "bank_statement",
    "email_body",
    "other",
    "unknown",
)

# matched: high-confidence, no RM step. needs_rm_confirm: low confidence or
# conflicting evidence. unmatched: no candidate. rejected: RM said "not ours".
BLUE_MATCH_STATUSES = ("pending", "matched", "needs_rm_confirm", "rm_confirmed", "unmatched", "rejected")

BLUE_EXTRACTION_STATUSES = ("queued", "running", "succeeded", "failed", "skipped", "superseded")

BLUE_REVIEW_READINESS = ("collecting", "needs_client_input", "needs_rm_review", "ready", "written_back")

BLUE_EMAIL_STATUSES = ("draft", "pending_approval", "approved", "sent", "discarded", "failed")

BLUE_APPROVAL_KINDS = ("client_match", "client_email", "write_back", "figure_correction")
BLUE_APPROVAL_STATUSES = ("pending", "approved", "rejected", "expired")

# Dashboard Draft email. The API inserts a row; the worker fills result. NULL until the worker finishes.
BLUE_DRAFT_REQUEST_RESULTS = ("drafted", "refused", "failed")

# One challan per client per quarter. parsed = file read, not yet confirmed. recorded = quarter marked paid.
BLUE_CHALLAN_SOURCES = ("email", "upload")
BLUE_CHALLAN_STATUSES = ("parsed", "recorded")

# Capital-gains statements (blue_cg_*). Segments/gain types match tax-engine's ExcelTradeRecord.
BLUE_CG_STATEMENT_STATUSES = ("read", "verified", "needs_rm", "approved", "pushed", "failed", "superseded")
BLUE_CG_SEGMENTS = ("Equity", "F&O", "Currency", "Commodity", "Intraday", "MF", "NonEquity", "Buyback")
BLUE_CG_GAIN_TYPES = ("LTCG", "STCG", "Speculation", "Intraday")
# ok: use it. flagged: a check failed, RM to look. excluded: outside FY / duplicate / RM said drop.
BLUE_CG_TXN_STATUSES = ("ok", "flagged", "excluded")
BLUE_CG_CORRECTION_SOURCES = ("auto", "rm", "revert")

# Delta mail pipeline. NULL pipeline_status means the 10-minute poller still owns the row.
BLUE_INTAKE_PIPELINE_STATUSES = ("received", "processing", "done", "failed", "unreadable")
BLUE_DOCUMENT_PIPELINE_STATUSES = ("received", "processing", "done", "unreadable", "failed")
BLUE_NOTICED_BY = ("webhook", "poll", "pending_check")
BLUE_JOB_TYPES = (
    "sync_mailbox",
    "process_email",
    "process_document",
    "read_cg_trades",
    "finalize_noticed_by",
    "renew_subscription",
    "recreate_subscription",
    "audit_mailbox",
    "stuck_mail",
    "archive_jobs",
    "fa_build_list",
    "fa_residency_sync",
)
BLUE_JOB_STATUSES = ("pending", "running", "done", "dead", "archived")

# Foreign assets (blue_fa_*). Schedule FA tables 1–10 = A1, A2, A3, A4, B, C, D, E, F, G in ITR order.
# scheduled: on the season list, first mail not sent. waiting: asked, no statement. to_review: figures read.
# needs_figures: no statement exists (e.g. unlisted ESOPs), RM enters figures. manual: RM entered them.
# closed_prior: closed before the calendar year. not_reportable: RM removed it from this year's return.
BLUE_FA_ACCOUNT_STATUSES = (
    "scheduled",
    "waiting",
    "issue",
    "to_review",
    "approved",
    "needs_figures",
    "manual",
    "closed_prior",
    "not_reportable",
)
# proposed: BLUE cleaned last year's filed name and the RM hasn't confirmed it. new: not on last year's return.
BLUE_FA_NAME_STATUSES = ("proposed", "confirmed", "new")
# partial: statement doesn't cover the year. year: wrong year. person: another holder's statement.
BLUE_FA_ISSUE_CODES = ("partial", "year", "password", "person", "no_figures")
BLUE_SUBSCRIPTION_STATUSES = ("active", "expired", "failed")
