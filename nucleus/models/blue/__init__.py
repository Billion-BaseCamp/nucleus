"""BLUE — advance-tax copilot (repo ``at-copilot``).

Clients email advance-tax documents to an intake mailbox. BLUE matches each
document to a client, extracts the figures, reviews the quarter against last
quarter, briefs the RM on Teams, drafts RM-approved client emails and writes
approved inputs into advance tax. These tables hold all of that state so the
agent itself stays stateless.

Design: https://github.com/Billion-BaseCamp/at-copilot/blob/main/docs/DESIGN.md

Generate the tables with Alembic autogenerate. Do not hand-write the migration.
"""

from nucleus.models.blue.constants import (
    BLUE_APPROVAL_KINDS,
    BLUE_APPROVAL_STATUSES,
    BLUE_CG_CORRECTION_SOURCES,
    BLUE_CG_GAIN_TYPES,
    BLUE_CG_SEGMENTS,
    BLUE_CG_STATEMENT_STATUSES,
    BLUE_CG_TXN_STATUSES,
    BLUE_DOCUMENT_TYPES,
    BLUE_DOCUMENT_PIPELINE_STATUSES,
    BLUE_DRAFT_REQUEST_RESULTS,
    BLUE_DOCUMENT_TYPES,
    BLUE_INTAKE_PIPELINE_STATUSES,
    BLUE_JOB_STATUSES,
    BLUE_JOB_TYPES,
    BLUE_NOTICED_BY,
    BLUE_SUBSCRIPTION_STATUSES,
    BLUE_EMAIL_STATUSES,
    BLUE_EXTRACTION_STATUSES,
    BLUE_FA_ACCOUNT_STATUSES,
    BLUE_FA_ISSUE_CODES,
    BLUE_FA_NAME_STATUSES,
    BLUE_MATCH_STATUSES,
    BLUE_REVIEW_READINESS,
)
from nucleus.models.blue.challan import BlueChallan
from nucleus.models.blue.foreign_assets import BlueFaAccount, BlueFaPersonYear
from nucleus.models.blue.intake import BlueIntakeDocument, BlueIntakeMessage
from nucleus.models.blue.extraction import BlueExtractedField, BlueExtraction
from nucleus.models.blue.review import BlueQuarterReview
from nucleus.models.blue.outreach import BlueApproval, BlueClientEmail, BlueDraftRequest
from nucleus.models.blue.audit import BlueEvent, BlueRmIdentity
from nucleus.models.blue.web_session import BlueWebSession
from nucleus.models.blue.capital_gains import BlueCgCorrection, BlueCgStatement, BlueCgTransaction
from nucleus.models.blue.mail_queue import (
    BlueGraphSubscription,
    BlueJob,
    BlueMailboxSyncState,
    BlueWebhookEvent,
)

__all__ = [
    "BLUE_APPROVAL_KINDS",
    "BLUE_APPROVAL_STATUSES",
    "BLUE_CG_CORRECTION_SOURCES",
    "BLUE_CG_GAIN_TYPES",
    "BLUE_CG_SEGMENTS",
    "BLUE_CG_STATEMENT_STATUSES",
    "BLUE_CG_TXN_STATUSES",
    "BLUE_DOCUMENT_TYPES",
    "BLUE_DOCUMENT_PIPELINE_STATUSES",
    "BLUE_DOCUMENT_TYPES",
    "BLUE_INTAKE_PIPELINE_STATUSES",
    "BLUE_JOB_STATUSES",
    "BLUE_JOB_TYPES",
    "BLUE_NOTICED_BY",
    "BLUE_SUBSCRIPTION_STATUSES",
    "BLUE_EMAIL_STATUSES",
    "BLUE_EXTRACTION_STATUSES",
    "BLUE_FA_ACCOUNT_STATUSES",
    "BLUE_FA_ISSUE_CODES",
    "BLUE_FA_NAME_STATUSES",
    "BLUE_MATCH_STATUSES",
    "BLUE_REVIEW_READINESS",
    "BlueApproval",
    "BlueChallan",
    "BlueCgCorrection",
    "BlueCgStatement",
    "BlueCgTransaction",
    "BlueClientEmail",
    "BlueDraftRequest",
    "BLUE_DRAFT_REQUEST_RESULTS",
    "BlueEvent",
    "BlueFaAccount",
    "BlueFaPersonYear",
    "BlueGraphSubscription",
    "BlueJob",
    "BlueExtractedField",
    "BlueExtraction",
    "BlueIntakeDocument",
    "BlueIntakeMessage",
    "BlueQuarterReview",
    "BlueRmIdentity",
    "BlueMailboxSyncState",
    "BlueQuarterReview",
    "BlueRmIdentity",
    "BlueWebhookEvent",
    "BlueWebSession",
]
