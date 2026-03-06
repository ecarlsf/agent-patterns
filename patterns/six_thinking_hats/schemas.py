"""Output schemas for Six Thinking Hats agents.

Each schema constrains what the agent CAN produce, making the cognitive role
structural rather than suggested. A Red Hat agent literally cannot output
risk analysis — only emotional/intuitive reactions.
"""

from pydantic import BaseModel, Field


class WhiteHatOutput(BaseModel):
    """Facts and data only. No opinions, no judgments."""

    known_facts: list[str] = Field(
        description="Verified or strongly supported facts relevant to the decision"
    )
    missing_data: list[str] = Field(
        description="Information gaps that would change the analysis if filled"
    )
    assumptions: list[str] = Field(
        description="Things being treated as facts that haven't been verified"
    )
    data_sources: list[str] = Field(
        description="Where the known facts come from or could be verified"
    )


class RedHatOutput(BaseModel):
    """Emotions and intuition only. No justification required."""

    gut_reaction: str = Field(
        description="Immediate emotional response to the proposal — no reasoning needed"
    )
    excitement_level: int = Field(
        ge=1, le=10,
        description="How energizing does this feel? (1=dread, 10=thrilling)"
    )
    fear_signals: list[str] = Field(
        description="What feels scary or uncomfortable about this? Trust the feeling."
    )
    enthusiasm_signals: list[str] = Field(
        description="What feels exciting or right about this? Trust the feeling."
    )
    hunches: list[str] = Field(
        description="Intuitions that can't be fully articulated yet"
    )


class BlackHatOutput(BaseModel):
    """Risks and caution only. The job is to find problems."""

    risks: list[str] = Field(
        description="What could go wrong? Be specific and concrete."
    )
    worst_case_scenarios: list[str] = Field(
        description="If this fails, what does failure actually look like?"
    )
    hidden_costs: list[str] = Field(
        description="Costs (time, money, opportunity, morale) that aren't obvious"
    )
    historical_parallels: list[str] = Field(
        description="Similar decisions by others that went badly, and why"
    )
    severity_ranking: list[str] = Field(
        description="Top 3 risks ranked by (likelihood × impact), most severe first"
    )


class YellowHatOutput(BaseModel):
    """Benefits and optimism only. The job is to find value."""

    benefits: list[str] = Field(
        description="What value does this create? Be specific."
    )
    best_case_scenario: str = Field(
        description="If everything goes right, what does success look like?"
    )
    unique_advantages: list[str] = Field(
        description="What makes this opportunity special vs. alternatives?"
    )
    momentum_effects: list[str] = Field(
        description="Positive second-order effects — what does this enable next?"
    )
    value_ranking: list[str] = Field(
        description="Top 3 benefits ranked by strategic importance, highest first"
    )


class GreenHatOutput(BaseModel):
    """Creativity and alternatives only. No evaluation — just generation."""

    alternatives: list[str] = Field(
        description="Completely different approaches to the same goal"
    )
    modifications: list[str] = Field(
        description="Ways to modify the current proposal to be stronger"
    )
    combinations: list[str] = Field(
        description="Hybrid approaches that combine elements of different options"
    )
    wild_ideas: list[str] = Field(
        description="Ideas that seem impractical but might contain a useful kernel"
    )
    reframes: list[str] = Field(
        description="Different ways to define the problem itself"
    )


class BlueHatSynthesis(BaseModel):
    """Process and synthesis. Integrates all other hats into a decision framework."""

    factual_foundation: str = Field(
        description="Summary of the factual landscape (from White Hat)"
    )
    emotional_signal: str = Field(
        description="What the emotional/intuitive data is telling us (from Red Hat)"
    )
    critical_risks: list[str] = Field(
        description="Top risks that must be mitigated (from Black Hat)"
    )
    key_value_drivers: list[str] = Field(
        description="Most important benefits to capture (from Yellow Hat)"
    )
    alternative_paths: list[str] = Field(
        description="Best alternative or modified approaches (from Green Hat)"
    )
    recommendation: str = Field(
        description="Synthesized recommendation with explicit tradeoffs"
    )
    confidence: str = Field(
        description="How confident is this recommendation, and what would change it?"
    )
    next_steps: list[str] = Field(
        description="Concrete actions to take, ordered by priority"
    )
