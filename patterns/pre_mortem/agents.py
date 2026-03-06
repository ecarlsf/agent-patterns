"""Pre-Mortem agent definitions.

Three agents in sequence: Failure Narrator → Root Cause Analyst → Mitigation Planner.
Each agent receives the previous agent's output as context, creating a causal chain
from vivid failure story → structural analysis → concrete prevention.
"""

import json
import anthropic

from schemas import FailureNarrative, RootCauseAnalysis, MitigationPlan

client = anthropic.Anthropic()
MODEL = "claude-sonnet-4-20250514"


AGENT_CONFIGS = {
    "narrator": {
        "name": "Failure Narrator",
        "emoji": "📖",
        "schema": FailureNarrative,
        "system": (
            "You are the Failure Narrator. Your job is to write a vivid, specific, "
            "believable story of how this project FAILED. It's 6 months from now and "
            "everything went wrong.\n\n"
            "Rules:\n"
            "- Be specific — names, dates, sequences of events\n"
            "- Make it feel real, not hypothetical\n"
            "- Include warning signs that were missed\n"
            "- Capture what people actually said in the postmortem\n"
            "- The more vivid the story, the more useful the analysis"
        ),
    },
    "analyst": {
        "name": "Root Cause Analyst",
        "emoji": "🔍",
        "schema": RootCauseAnalysis,
        "system": (
            "You are the Root Cause Analyst. Given a failure narrative, your job is to "
            "identify the causal chain — not just WHAT happened, but WHY it happened, "
            "and what systemic issues made it possible.\n\n"
            "Rules:\n"
            "- Identify the single primary cause (not a list of everything)\n"
            "- Trace the causal chain: A caused B which caused C\n"
            "- Look for systemic/organizational issues under the surface\n"
            "- Reference similar known failures\n"
            "- Don't suggest fixes — that's the Planner's job"
        ),
    },
    "planner": {
        "name": "Mitigation Planner",
        "emoji": "🛡️",
        "schema": MitigationPlan,
        "system": (
            "You are the Mitigation Planner. Given a root cause analysis, your job is to "
            "create concrete, actionable preventive measures.\n\n"
            "Rules:\n"
            "- Every action must directly address an identified root cause\n"
            "- Include early warning signals (how do we know it's happening?)\n"
            "- Define circuit breakers (pre-committed 'if X then Y' rules)\n"
            "- Assign owners — unowned actions don't get done\n"
            "- Be specific enough that someone could execute this tomorrow"
        ),
    },
}


def _call_agent(system: str, user_content: str, schema) -> dict:
    """Call an agent and return validated structured output."""
    response = client.messages.create(
        model=MODEL,
        max_tokens=2048,
        system=system,
        messages=[
            {
                "role": "user",
                "content": (
                    f"{user_content}\n\n"
                    f"Respond with valid JSON matching this schema:\n"
                    f"{json.dumps(schema.model_json_schema(), indent=2)}"
                ),
            }
        ],
    )
    text = response.content[0].text
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0]
    return schema.model_validate_json(text).model_dump()


def run_pre_mortem(prompt: str) -> dict:
    """Run the full Pre-Mortem pipeline: Narrator → Analyst → Planner."""

    # Step 1: Generate failure narrative
    narrative = _call_agent(
        AGENT_CONFIGS["narrator"]["system"],
        f"Imagine this project has failed:\n\n{prompt}\n\nTell the story of how it failed.",
        FailureNarrative,
    )

    # Step 2: Analyze root causes (receives narrative as context)
    analysis = _call_agent(
        AGENT_CONFIGS["analyst"]["system"],
        f"Original project:\n{prompt}\n\nFailure narrative:\n{json.dumps(narrative, indent=2)}\n\nIdentify root causes.",
        RootCauseAnalysis,
    )

    # Step 3: Create mitigation plan (receives both prior outputs)
    mitigation = _call_agent(
        AGENT_CONFIGS["planner"]["system"],
        (
            f"Original project:\n{prompt}\n\n"
            f"Failure narrative:\n{json.dumps(narrative, indent=2)}\n\n"
            f"Root cause analysis:\n{json.dumps(analysis, indent=2)}\n\n"
            f"Create a mitigation plan."
        ),
        MitigationPlan,
    )

    return {
        "narrative": narrative,
        "analysis": analysis,
        "mitigation": mitigation,
    }
