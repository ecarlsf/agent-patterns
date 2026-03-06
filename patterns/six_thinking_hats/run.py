#!/usr/bin/env python3
"""Run the Six Thinking Hats analysis on a decision or situation.

Usage:
    python run.py --prompt "Should we build a mobile app or focus on web first?"
    python run.py --prompt "We're considering hiring a CTO" --verbose
    python run.py --prompt "Should we pivot to enterprise?" --output results.json
"""

import argparse
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from agents import HAT_CONFIGS, run_hat, run_synthesis

console = Console()


def main():
    parser = argparse.ArgumentParser(description="Six Thinking Hats multi-agent analysis")
    parser.add_argument("--prompt", required=True, help="The decision or situation to analyze")
    parser.add_argument("--verbose", action="store_true", help="Show each hat's full output")
    parser.add_argument("--output", type=str, help="Save full results to JSON file")
    parser.add_argument("--sequential", action="store_true", help="Run hats sequentially (default: parallel)")
    args = parser.parse_args()

    console.print(Panel(args.prompt, title="Decision Under Analysis", border_style="blue"))
    console.print()

    # Run the 5 analytical hats (all except Blue, which synthesizes)
    hat_outputs = {}
    hat_keys = list(HAT_CONFIGS.keys())

    if args.sequential:
        for key in hat_keys:
            config = HAT_CONFIGS[key]
            console.print(f"{config['emoji']}  Running {config['name']}...", style="dim")
            start = time.time()
            hat_outputs[key] = run_hat(key, args.prompt)
            elapsed = time.time() - start
            console.print(f"   Done in {elapsed:.1f}s", style="dim")
    else:
        console.print("Running 5 hats in parallel...", style="dim")
        start = time.time()
        with ThreadPoolExecutor(max_workers=5) as executor:
            futures = {executor.submit(run_hat, key, args.prompt): key for key in hat_keys}
            for future in as_completed(futures):
                key = futures[future]
                config = HAT_CONFIGS[key]
                try:
                    hat_outputs[key] = future.result()
                    console.print(f"  {config['emoji']}  {config['name']} complete", style="dim")
                except Exception as e:
                    console.print(f"  {config['emoji']}  {config['name']} FAILED: {e}", style="red")
                    sys.exit(1)
        elapsed = time.time() - start
        console.print(f"All hats complete in {elapsed:.1f}s\n", style="dim")

    # Show individual hat outputs if verbose
    if args.verbose:
        for key in hat_keys:
            config = HAT_CONFIGS[key]
            console.print(Panel(
                json.dumps(hat_outputs[key], indent=2),
                title=f"{config['emoji']}  {config['name']}",
                border_style="dim",
            ))
            console.print()

    # Run Blue Hat synthesis
    console.print("🔵  Running Blue Hat synthesis...", style="bold blue")
    start = time.time()
    synthesis = run_synthesis(args.prompt, hat_outputs)
    elapsed = time.time() - start
    console.print(f"   Synthesis complete in {elapsed:.1f}s\n", style="dim")

    # Display synthesis
    console.print(Panel.fit("BLUE HAT SYNTHESIS", style="bold blue"))
    console.print()

    console.print(f"[bold]Factual Foundation:[/bold]\n{synthesis['factual_foundation']}\n")
    console.print(f"[bold]Emotional Signal:[/bold]\n{synthesis['emotional_signal']}\n")

    risks_table = Table(title="Critical Risks to Mitigate", show_header=False)
    risks_table.add_column("Risk")
    for risk in synthesis["critical_risks"]:
        risks_table.add_row(f"⚠️  {risk}")
    console.print(risks_table)
    console.print()

    value_table = Table(title="Key Value Drivers", show_header=False)
    value_table.add_column("Value")
    for val in synthesis["key_value_drivers"]:
        value_table.add_row(f"✅  {val}")
    console.print(value_table)
    console.print()

    alt_table = Table(title="Alternative Paths Worth Considering", show_header=False)
    alt_table.add_column("Alternative")
    for alt in synthesis["alternative_paths"]:
        alt_table.add_row(f"💡  {alt}")
    console.print(alt_table)
    console.print()

    console.print(Panel(synthesis["recommendation"], title="Recommendation", border_style="green"))
    console.print(f"[dim]Confidence: {synthesis['confidence']}[/dim]\n")

    console.print("[bold]Next Steps:[/bold]")
    for i, step in enumerate(synthesis["next_steps"], 1):
        console.print(f"  {i}. {step}")

    # Save full output
    if args.output:
        full_results = {
            "prompt": args.prompt,
            "hat_outputs": hat_outputs,
            "synthesis": synthesis,
        }
        with open(args.output, "w") as f:
            json.dump(full_results, f, indent=2)
        console.print(f"\n[dim]Full results saved to {args.output}[/dim]")


if __name__ == "__main__":
    main()
