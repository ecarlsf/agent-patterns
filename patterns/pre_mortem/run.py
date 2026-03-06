#!/usr/bin/env python3
"""Run a Pre-Mortem analysis on a project or decision.

Usage:
    python run.py --prompt "We're launching our AI feature to 10K users next Tuesday"
    python run.py --prompt "We're raising a Series A" --output results.json
"""

import argparse
import json
import time

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from agents import run_pre_mortem, AGENT_CONFIGS

console = Console()


def main():
    parser = argparse.ArgumentParser(description="Pre-Mortem multi-agent analysis")
    parser.add_argument("--prompt", required=True, help="The project or decision to pre-mortem")
    parser.add_argument("--output", type=str, help="Save full results to JSON file")
    args = parser.parse_args()

    console.print(Panel(args.prompt, title="🪦 Pre-Mortem Analysis", border_style="red"))
    console.print()

    console.print("Running 3-stage pipeline: Narrator → Analyst → Planner\n", style="dim")

    start = time.time()
    results = run_pre_mortem(args.prompt)
    elapsed = time.time() - start
    console.print(f"Pipeline complete in {elapsed:.1f}s\n", style="dim")

    # Display narrative
    n = results["narrative"]
    console.print(Panel(n["headline"], title="📖 Failure Narrative", border_style="red"))
    console.print("[bold]Timeline:[/bold]")
    for i, event in enumerate(n["timeline"], 1):
        console.print(f"  {i}. {event}")
    console.print(f"\n[bold]Ignored Warning Signs:[/bold]")
    for s in n["symptoms_ignored"]:
        console.print(f"  ⚠️  {s}")
    console.print(f"\n[bold]Impact:[/bold] {n['stakeholder_impact']}")
    console.print(f"\n[bold]What People Said After:[/bold]")
    for q in n["what_people_said_after"]:
        console.print(f'  💬 "{q}"')
    console.print()

    # Display root cause analysis
    a = results["analysis"]
    console.print(Panel(a["primary_cause"], title="🔍 Primary Root Cause", border_style="yellow"))
    console.print("[bold]Causal Chain:[/bold]")
    for i, link in enumerate(a["causal_chain"]):
        arrow = "→" if i < len(a["causal_chain"]) - 1 else "⬤"
        console.print(f"  {arrow} {link}")
    console.print()

    # Display mitigation plan
    m = results["mitigation"]
    console.print(Panel.fit("🛡️ MITIGATION PLAN", style="bold green"))

    table = Table(title="Preventive Actions")
    table.add_column("Action", style="white")
    table.add_column("Owner", style="cyan")
    for action, owner in zip(m["preventive_actions"], m["owner_assignments"]):
        table.add_row(action, owner)
    console.print(table)
    console.print()

    console.print("[bold]Early Warning Signals:[/bold]")
    for s in m["early_warning_signals"]:
        console.print(f"  🚨 {s}")

    console.print(f"\n[bold]Circuit Breakers:[/bold]")
    for cb in m["circuit_breakers"]:
        console.print(f"  🔴 {cb}")

    console.print(f"\n[bold]Review Cadence:[/bold] {m['review_cadence']}")

    if args.output:
        full = {"prompt": args.prompt, **results}
        with open(args.output, "w") as f:
            json.dump(full, f, indent=2)
        console.print(f"\n[dim]Full results saved to {args.output}[/dim]")


if __name__ == "__main__":
    main()
