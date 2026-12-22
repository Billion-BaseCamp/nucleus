# ITD as-filed ITR snapshots (separate from taxc itr_returns).
# Import order: header first, then fact tables that FK to it.

from nucleus.models.itr_filed.filed_year_summary import (
    ITRFiledYearSchedule,
    ITRFiledYearSummary,
)
from nucleus.models.itr_filed.headline import ITRFiledHeadline
from nucleus.models.itr_filed.salary import ITRFiledSalaryEmployer
from nucleus.models.itr_filed.house_property import ITRFiledHPProperty
from nucleus.models.itr_filed.other_sources import (
    ITRFiledOSDividend,
    ITRFiledOSDtaa,
    ITRFiledOSInterest,
    ITRFiledOSOtherLine,
)
from nucleus.models.itr_filed.capital_gains import ITRFiledCGBucket
from nucleus.models.itr_filed.business_profession import ITRFiledBPSummary
from nucleus.models.itr_filed.fsi_tr import ITRFiledFSICountry, ITRFiledTRCountry
from nucleus.models.itr_filed.foreign_assets import (
    ITRFiledFABankAccount,
    ITRFiledFACashValueInsurance,
    ITRFiledFACustodialAccount,
    ITRFiledFAEquityDebt,
    ITRFiledFAFinancialInterest,
    ITRFiledFAForeignTrust,
    ITRFiledFAImmovableProperty,
    ITRFiledFAOtherAsset,
    ITRFiledFAOtherForeignIncome,
    ITRFiledFASigningAuthority,
)
from nucleus.models.itr_filed.tax_credits import ITRFiledAdvanceTax, ITRFiledTaxDeducted
from nucleus.models.itr_filed.deductions import ITRFiledDeduction
from nucleus.models.itr_filed.exempt_income import ITRFiledEIExempt
from nucleus.models.itr_filed.assets_liabilities import ITRFiledALAsset
from nucleus.models.itr_filed.losses import ITRFiledLossSetoff
from nucleus.models.itr_filed.special_rates import ITRFiledSISpecialRate
from nucleus.models.itr_filed.esop import ITRFiledESOP
from nucleus.models.itr_filed.specified_persons import ITRFiledSPI

__all__ = [
    "ITRFiledYearSummary",
    "ITRFiledYearSchedule",
    "ITRFiledHeadline",
    "ITRFiledSalaryEmployer",
    "ITRFiledHPProperty",
    "ITRFiledOSInterest",
    "ITRFiledOSDividend",
    "ITRFiledOSOtherLine",
    "ITRFiledOSDtaa",
    "ITRFiledCGBucket",
    "ITRFiledBPSummary",
    "ITRFiledFSICountry",
    "ITRFiledTRCountry",
    "ITRFiledFABankAccount",
    "ITRFiledFACustodialAccount",
    "ITRFiledFAEquityDebt",
    "ITRFiledFACashValueInsurance",
    "ITRFiledFAFinancialInterest",
    "ITRFiledFAImmovableProperty",
    "ITRFiledFAOtherAsset",
    "ITRFiledFASigningAuthority",
    "ITRFiledFAForeignTrust",
    "ITRFiledFAOtherForeignIncome",
    "ITRFiledTaxDeducted",
    "ITRFiledAdvanceTax",
    "ITRFiledDeduction",
    "ITRFiledEIExempt",
    "ITRFiledALAsset",
    "ITRFiledLossSetoff",
    "ITRFiledSISpecialRate",
    "ITRFiledESOP",
    "ITRFiledSPI",
]
