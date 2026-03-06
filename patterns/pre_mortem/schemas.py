"""Output schemas for Pre-Mortem agents."""

from pydantic import BaseModel, Field


class FailureNarrative(BaseModel):
    """A vivid, specific story of how the project failed."""

    headline: str = Field(description="One-line summary of the failure (like a postmortem title)")
    timeline: list[str] = Field(
        description="Chronological sequence of events leading to failure, each 1-2 sentences"
    )
    symptoms_ignored: list[str] = Field(
        description="Warning signs that were visible but dismissed or missed"
    )
    stakeholder_impact: str = Field(
        description="Who was hurt and how — be specific about the human cost"
    )
    what_people_said_after: list[str] = Field(
        description="Quotes people would say in the postmortem (captures organizational dynamics)"
    )


class RootCauseAnalysis(BaseModel):
    """Structured root cause analysis of the failure narrative."""

    primary_cause: str = Field(description="The single most important reason for failure")
    contributing_factors: list[str] = Field(
        description="Secondary factors that enabled or accelerated the failure"
    )
    causal_chain: list[str] = Field(
        description="The chain of causation: A led to B, which caused C, which resulted in D"
    )
    systemic_issues: list[str] = Field(
        description="Organizational or structural problems underneath the surface causes"
    )
    similar_failures: list[str] = Field(
        description="Known examples where similar root causes led to similar outcomes"
    )


class MitigationPlan(BaseModel):
    """Concrete preventive actions derived from root cause analysis."""

    preventive_actions: list[str] = Field(
        description="Actions to take NOW that directly address root causes"
    )
    early_warning_signals: list[str] = Field(
        description="Observable indicators that the failure mode is materializing"
    )
    circuit_breakers: list[str] = Field(
        description="Pre-committed decision rules: 'If X happens, we immediately do Y'"
    )
    owner_assignments: list[str] = Field(
        description="Each preventive action paired with who should own it"
    )
    review_cadence: str = Field(
        description="When and how to re-evaluate whether these mitigations are working"
    )
