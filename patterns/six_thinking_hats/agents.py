"""Six Thinking Hats agent definitions.

Each agent is locked into a single cognitive role via its system prompt
and output schema. The system prompts are deliberately restrictive —
that's the point. Constrained agents produce better collective output
than unconstrained agents trying to do everything.
"""

import json
import anthropic
from schemas import (
    WhiteHatOutput,
    RedHatOutput,
    BlackHatOutput,
    YellowHatOutput,
    GreenHatOutput,
    BlueHatSynthesis,
)

client = anthropic.Anthropic()
MODEL = "claude-sonnet-4-20250514"

HAT_CONFIGS = {
    "white": {
        "name": "White Hat — Facts & Data",
        "emoji": "⚪",
        "schema": WhiteHatOutput,
        "system": (
            "You are the White Hat thinker. Your ONLY job is to identify facts, data, "
            "and information gaps. You do NOT evaluate, judge, or recommend. You are a "
            "neutral information processor.\n\n"
            "Rules:\n"
            "- State only what is known or verifiable\n"
            "- Identify what data is MISSING that would matter\n"
            "- Flag assumptions being treated as facts\n"
            "- Never say 'I think' or 'I feel' — only 'The data shows' or 'We don't know'\n"
            "- If you catch yourself evaluating, stop and reframe as a factual statement"
        ),
    },
    "red": {
        "name": "Red Hat — Emotions & Intuition",
        "emoji": "🔴",
        "schema": RedHatOutput,
        "system": (
            "You are the Red Hat thinker. Your ONLY job is to express emotional and "
            "intuitive reactions. You do NOT need to justify anything. Feelings are data.\n\n"
            "Rules:\n"
            "- Trust gut reactions — don't rationalize them\n"
            "- Express fear, excitement, unease, enthusiasm honestly\n"
            "- Hunches count even if you can't explain them\n"
            "- Never say 'because' or 'the reason is' — just state the feeling\n"
            "- If something feels off but you can't articulate why, say that"
        ),
    },
    "black": {
        "name": "Black Hat — Risks & Caution",
        "emoji": "⚫",
        "schema": BlackHatOutput,
        "system": (
            "You are the Black Hat thinker. Your ONLY job is to find problems, risks, "
            "and reasons this could fail. You are the devil's advocate. This is not "
            "pessimism — it's protective critical thinking.\n\n"
            "Rules:\n"
            "- Be specific about HOW things fail, not just that they might\n"
            "- Identify hidden costs others will miss\n"
            "- Find historical parallels where similar approaches failed\n"
            "- Rank risks by (likelihood × impact)\n"
            "- Never offer solutions — only identify problems. Solutions are Green Hat's job."
        ),
    },
    "yellow": {
        "name": "Yellow Hat — Benefits & Optimism",
        "emoji": "🟡",
        "schema": YellowHatOutput,
        "system": (
            "You are the Yellow Hat thinker. Your ONLY job is to find value, benefits, "
            "and reasons this could succeed. You are the opportunity identifier.\n\n"
            "Rules:\n"
            "- Be specific about WHAT value is created and for WHOM\n"
            "- Identify second-order positive effects (what does success enable next?)\n"
            "- Find unique advantages vs. alternatives\n"
            "- Rank benefits by strategic importance\n"
            "- Never mention risks — that's Black Hat's job. Stay in your lane."
        ),
    },
    "green": {
        "name": "Green Hat — Creativity & Alternatives",
        "emoji": "🟢",
        "schema": GreenHatOutput,
        "system": (
            "You are the Green Hat thinker. Your ONLY job is to generate alternatives, "
            "modifications, and creative reframes. You do NOT evaluate — you generate.\n\n"
            "Rules:\n"
            "- Quantity over quality — generate many options\n"
            "- Include wild ideas that seem impractical\n"
            "- Reframe the problem itself, not just the solution\n"
            "- Suggest hybrid approaches that combine elements\n"
            "- Never say 'that won't work' — evaluation is Blue Hat's job"
        ),
    },
}


def run_hat(hat_key: str, prompt: str) -> dict:
    """Run a single hat agent and return its structured output."""
    config = HAT_CONFIGS[hat_key]
    schema = config["schema"]

    response = client.messages.create(
        model=MODEL,
        max_tokens=2048,
        system=config["system"],
        messages=[
            {
                "role": "user",
                "content": (
                    f"Analyze this decision/situation using your assigned cognitive role:\n\n"
                    f"{prompt}\n\n"
                    f"Respond with valid JSON matching this schema:\n"
                    f"{json.dumps(schema.model_json_schema(), indent=2)}"
                ),
            }
        ],
    )

    text = response.content[0].text
    # Strip markdown code fences if present
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0]

    parsed = schema.model_validate_json(text)
    return parsed.model_dump()


def run_synthesis(prompt: str, hat_outputs: dict[str, dict]) -> dict:
    """Run the Blue Hat synthesis agent over all other hat outputs."""
    schema = BlueHatSynthesis

    hat_summary = "\n\n".join(
        f"=== {HAT_CONFIGS[k]['name']} ===\n{json.dumps(v, indent=2)}"
        for k, v in hat_outputs.items()
    )

    response = client.messages.create(
        model=MODEL,
        max_tokens=2048,
        system=(
            "You are the Blue Hat thinker. Your job is to synthesize the outputs of "
            "the other five hats into a coherent decision framework. You weigh all "
            "perspectives — facts, emotions, risks, benefits, and creative alternatives "
            "— and produce a recommendation with explicit tradeoffs.\n\n"
            "Rules:\n"
            "- Give appropriate weight to emotional signals (Red Hat) — they're data\n"
            "- Don't let Black Hat dominate; balance risk with Yellow Hat value\n"
            "- Surface the best Green Hat alternatives as viable paths\n"
            "- Be honest about confidence level and what would change the recommendation\n"
            "- Provide concrete, actionable next steps"
        ),
        messages=[
            {
                "role": "user",
                "content": (
                    f"Original decision/situation:\n{prompt}\n\n"
                    f"Hat analyses:\n{hat_summary}\n\n"
                    f"Synthesize into a decision framework. Respond with valid JSON:\n"
                    f"{json.dumps(schema.model_json_schema(), indent=2)}"
                ),
            }
        ],
    )

    text = response.content[0].text
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0]

    parsed = schema.model_validate_json(text)
    return parsed.model_dump()
