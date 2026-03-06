# Six Thinking Hats 🎩

**6 parallel agents, each locked into a distinct cognitive mode.**

Based on [Edward de Bono's Six Thinking Hats](https://en.wikipedia.org/wiki/Six_Thinking_Hats), this pattern forces comprehensive evaluation by preventing any single agent from "doing everything." Each hat can only see the problem through its assigned lens.

## The Hats

| Hat | Color | Cognitive Role | What It Produces |
|-----|-------|---------------|-----------------|
| **White** | ⚪ | Facts & data | What do we know? What's missing? What would we need to verify? |
| **Red** | 🔴 | Emotions & intuition | Gut reactions, hunches, emotional responses — no justification required |
| **Black** | ⚫ | Risks & caution | What could go wrong? Why might this fail? Devil's advocate |
| **Yellow** | 🟡 | Benefits & optimism | What's the best case? Why could this work? Value identification |
| **Green** | 🟢 | Creativity & alternatives | What else could we do? Novel approaches, lateral thinking |
| **Blue** | 🔵 | Process & synthesis | Orchestrates the other hats, synthesizes into a decision framework |

## Why This Works Better Than a Single Prompt

A single "analyze this decision" prompt lets the LLM self-organize its reasoning, which means it tends to:
- Over-index on risks (negativity bias in RLHF-trained models)
- Skip emotional/intuitive signals
- Converge on "safe" recommendations
- Miss creative alternatives

By forcing parallel, independent evaluation and then synthesizing, you get genuine cognitive diversity from a single model.

## Usage

```bash
python run.py --prompt "Should we pivot from B2B to B2C?"
python run.py --prompt "We're considering hiring a CTO vs. using AI coding tools" --verbose
```

## Example Output

See `examples/` for full outputs. The synthesized result looks like:

```
══ BLUE HAT SYNTHESIS ══

Decision Framework:
- Factual gaps identified: [from White Hat]
- Emotional signals: [from Red Hat]
- Key risks to mitigate: [from Black Hat]
- Value drivers: [from Yellow Hat]
- Alternative approaches: [from Green Hat]

Recommendation: [weighted synthesis with explicit tradeoffs]
Confidence: [with reasoning about what would change the recommendation]
```
