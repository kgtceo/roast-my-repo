"""`roast-my-repo` CLI — a friendly roast + real improvements for a public GitHub repo.

    roast-my-repo roast kgtceo/llm-red-team
    roast-my-repo roast https://github.com/kgtceo/arch-review
"""

from __future__ import annotations

import typer
from rich.console import Console
from rich.panel import Panel

from .client import LLMClient
from .config import Settings
from .roaster import Roaster

app = typer.Typer(add_completion=False, help="A witty-but-fair roast of a public GitHub repo — with real improvements.")
console = Console()


@app.callback()
def _root() -> None:
    """Roast a public GitHub repo (funny, but the improvements are real)."""


@app.command()
def roast(ref: str = typer.Argument(..., help="owner/repo or a GitHub repo URL.")) -> None:
    settings = Settings.from_env()
    roaster = Roaster(LLMClient(settings))
    with console.status(f"Reading {ref}…"):
        result = roaster.roast(ref)

    console.print(Panel(f"[bold]{result.repo}[/]  ·  grade [bold]{result.grade}[/]", border_style="magenta"))
    console.print("\n[bold]🔥 Roast[/]")
    for line in result.roast:
        console.print(f"  • {line}")
    console.print("\n[bold green]✓ Strengths[/]")
    for s in result.strengths:
        console.print(f"  • {s}")
    console.print("\n[bold cyan]→ Actually, do these[/]")
    for imp in result.improvements:
        console.print(f"  • {imp}")
    console.print(f"\n[dim]{result.verdict}[/]")


if __name__ == "__main__":
    app()
