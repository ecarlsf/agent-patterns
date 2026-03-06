# Dialectic Reasoning ⚖️

**Thesis → Antithesis → Synthesis. Force genuine intellectual tension before resolving.**

Based on [Hegelian dialectic](https://en.wikipedia.org/wiki/Dialectic#Hegelian_dialectic), this pattern prevents premature convergence by requiring a strong case FOR, a strong case AGAINST, and only then a synthesis that honestly accounts for the tension.

## The Agents

1. **Thesis** — Makes the strongest possible case for the proposal
2. **Antithesis** — Makes the strongest possible case against it (receives the Thesis as context, must directly engage with its arguments)
3. **Synthesis** — Finds what's true in both positions and produces a resolution that's stronger than either alone

## The Key Design Choice

The Antithesis agent receives the Thesis output and is required to **directly engage** with its specific arguments — not just make a generic counter-case. This forces real dialectical tension rather than parallel monologues.

## Usage

```bash
python run.py --prompt "Should startups use AI coding tools for their MVP?"
python run.py --prompt "Is remote work better for product development?" --output results.json
```
