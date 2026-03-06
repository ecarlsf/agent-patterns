"""Dialectic agent definitions.

Three agents in sequence: Thesis → Antithesis → Synthesis.
The Antithesis MUST engage with the Thesis's specific arguments.
"""

import json
import anthropic

from schemas import ThesisOutput, AntithesisOutput, SynthesisOutput

client = anthropic.Anthropic()
MODEL = "claude-sonnet-4-20250514"


def _call_agent(system: str, user_content: str, schema) -> dict:
    response = client.messages.create(
        model=MODEL,
        max_tokens=2048,
        system=system,
        messages=[{"role": "user", "content": (
            f"{user_content}\n\nRespond with valid JSON matching this schema:\n"
            f"{json.dumps(schema.model_json_schema(), indent=2)}"
        )}],
    )
    text = response.content[0].text
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0]
    return schema.model_validate_json(text).model_dump()


def run_dialectic(prompt: str) -> dict:
    """Run the full Dialectic pipeline: Thesis → Antithesis → Synthesis."""

    thesis = _call_agent(
        system=(
            "You are the Thesis advocate. Make the STRONGEST possible case FOR the "
            "proposal. You genuinely believe this is right.\n\n"
            "Rules:\n"
            "- Be specific and evidence-based, not generic\n"
            "- Acknowledge likely objections — then argue they're outweighed\n"
            "- Identify what's at stake if this position is rejected\n"
            "- Your job is to be compelling, not balanced"
        ),
        user_content=f"Make the strongest case FOR this position:\n\n{prompt}",
        schema=ThesisOutput,
    )

    antithesis = _call_agent(
        system=(
            "You are the Antithesis advocate. Make the STRONGEST possible case AGAINST "
            "the Thesis. You must DIRECTLY ENGAGE with the Thesis's specific arguments — "
            "no generic counter-arguments.\n\n"
            "Rules:\n"
            "- Rebut the Thesis point by point\n"
            "- Identify blind spots and hidden assumptions in the Thesis\n"
            "- Find the Thesis's strongest argument and attack it specifically\n"
            "- Your job is to stress-test, not be balanced"
        ),
        user_content=(
            f"Original question:\n{prompt}\n\n"
            f"The Thesis argues:\n{json.dumps(thesis, indent=2)}\n\n"
            f"Make the strongest case AGAINST this Thesis. Engage directly with its arguments."
        ),
        schema=AntithesisOutput,
    )

    synthesis = _call_agent(
        system=(
            "You are the Synthesizer. You've heard both sides argue their strongest case. "
            "Now find what's genuinely true in each and produce a resolution that's "
            "stronger than either position alone.\n\n"
            "Rules:\n"
            "- Don't split the difference — find a higher-order truth\n"
            "- Acknowledge remaining tension honestly\n"
            "- Check if the original either/or framing was a false dichotomy\n"
            "- Recommend a specific action, not a vague 'it depends'\n"
            "- Identify what would cause this synthesis to break down"
        ),
        user_content=(
            f"Original question:\n{prompt}\n\n"
            f"Thesis:\n{json.dumps(thesis, indent=2)}\n\n"
            f"Antithesis:\n{json.dumps(antithesis, indent=2)}\n\n"
            f"Synthesize these positions."
        ),
        schema=SynthesisOutput,
    )

    return {"thesis": thesis, "antithesis": antithesis, "synthesis": synthesis}
