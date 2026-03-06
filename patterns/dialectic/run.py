#!/usr/bin/env python3
"""Run Dialectic reasoning on a question or proposal.

Usage:
    python run.py --prompt "Should startups use AI coding tools for their MVP?"
    python run.py --prompt "Is remote work better for product development?" --output results.json
"""

import argparse
import json
import time

from rich.console import Console
from rich.panel import Panel

from agents import run_dialectic

console = Console()


def main():
    parser = argparse.ArgumentParser(description="Dialectic multi-agent reasoning")
    parser.add_argument("--prompt", required=True, help="The question or proposal to analyze")
    parser.add_argument("--output", type=str, help="Save full results to JSON file")
    args = parser.parse_args()

    console.print(Panel(args.prompt, title="⚖️ Dialectic Analysis", border_style="magenta"))
    console.print()

    console.print("Running 3-stage pipeline: Thesis → Antithesis → Synthesis\n", style="dim")
    start = time.time()
    results = run_dialectic(args.prompt)
    elapsed = time.time() - start
    console.print(f"Pipeline complete in {elapsed:.1f}s\n", style="dim")

    # Thesis
    t = results["thesis"]
    console.print(Panel(t["core_argument"], title="📗 THESIS", border_style="green"))
    console.print("[bold]Supporting Points:[/bold]")
    for p in t["supporting_points"]:
        console.print(f"  ✅ {p}")
    console.print(f"\n[bold]Strongest Evidence:[/bold] {t['strongest_evidence']}")
    console.print(f"[bold]Stakes if rejected:[/bold] {t['stakes']}\n")

    # Antithesis
    a = results["antithesis"]
    console.print(Panel(a["core_counter"], title="📕 ANTITHESIS", border_style="red"))
    console.print("[bold]Direct Rebuttals:[/bold]")
    for r in a["direct_rebuttals"]:
        console.print(f"  ❌ {r}")
    console.print(f"\n[bold]Thesis Blind Spots:[/bold]")
    for b in a["thesis_blind_spots"]:
        console.print(f"  👁️  {b}")
    console.print(f"\n[bold]Hidden Assumptions Exposed:[/bold]")
    for h in a["hidden_assumptions"]:
        console.print(f"  🔎 {h}")
    console.print(f"[bold]Stakes if accepted:[/bold] {a['stakes']}\n")

    # Synthesis
    s = results["synthesis"]
    console.print(Panel(s["synthesized_position"], title="📘 SYNTHESIS", border_style="blue"))
    console.print(f"[bold]False Dichotomy?[/bold] {s['false_dichotomy']}\n")
    console.print("[bold]What Thesis Gets Right:[/bold]")
    for item in s["what_thesis_gets_right"]:
        console.print(f"  ✅ {item}")
    console.print("[bold]What Antithesis Gets Right:[/bold]")
    for item in s["what_antithesis_gets_right"]:
        console.print(f"  ✅ {item}")
    console.print(f"\n[bold]Remaining Tension:[/bold] {s['remaining_tension']}")
    console.print(Panel(s["recommended_action"], title="→ Recommended Action", border_style="green"))
    console.print("[bold]Conditions for Revision:[/bold]")
    for c in s["conditions_for_revision"]:
        console.print(f"  🔄 {c}")

    if args.output:
        full = {"prompt": args.prompt, **results}
        with open(args.output, "w") as f:
            json.dump(full, f, indent=2)
        console.print(f"\n[dim]Full results saved to {args.output}[/dim]")


if __name__ == "__main__":
    main()
