"""Output schemas for Dialectic agents."""

from pydantic import BaseModel, Field


class ThesisOutput(BaseModel):
    """The strongest possible case FOR the proposal."""

    core_argument: str = Field(description="The central thesis in 2-3 sentences")
    supporting_points: list[str] = Field(
        description="Key evidence and reasoning supporting the thesis"
    )
    strongest_evidence: str = Field(
        description="The single most compelling piece of evidence or argument"
    )
    anticipated_objections: list[str] = Field(
        description="Objections the thesis acknowledges but argues are outweighed"
    )
    stakes: str = Field(
        description="What's at risk if we DON'T follow this thesis?"
    )


class AntithesisOutput(BaseModel):
    """The strongest possible case AGAINST — must directly engage the Thesis."""

    core_counter: str = Field(description="The central counter-argument in 2-3 sentences")
    direct_rebuttals: list[str] = Field(
        description="Point-by-point responses to the Thesis's supporting arguments"
    )
    thesis_blind_spots: list[str] = Field(
        description="What the Thesis missed, ignored, or underweighted"
    )
    strongest_counter_evidence: str = Field(
        description="The single most compelling argument against the Thesis"
    )
    hidden_assumptions: list[str] = Field(
        description="Unstated assumptions in the Thesis that don't hold up"
    )
    stakes: str = Field(
        description="What's at risk if we DO follow the Thesis?"
    )


class SynthesisOutput(BaseModel):
    """Resolution that's stronger than either position alone."""

    what_thesis_gets_right: list[str] = Field(
        description="Valid insights from the Thesis position"
    )
    what_antithesis_gets_right: list[str] = Field(
        description="Valid insights from the Antithesis position"
    )
    false_dichotomy: str = Field(
        description="Is the either/or framing itself wrong? What's the reframe?"
    )
    synthesized_position: str = Field(
        description="A position that honestly integrates the strongest elements of both"
    )
    remaining_tension: str = Field(
        description="What genuine disagreement remains even after synthesis?"
    )
    recommended_action: str = Field(
        description="What to actually do, given this synthesis"
    )
    conditions_for_revision: list[str] = Field(
        description="What new information would cause this synthesis to break down?"
    )
