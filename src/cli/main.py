import typer
import time
import sys
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table
from typing import Optional
from pathlib import Path # Added for Step 12.1.1 Path Abstraction

# Phase 3, 4, 5, 8, 9, 11 & 12 Imports
from src.parsers.base_parser import BaseParser 
from src.core.engine import AssessmentEngine
from src.detectors.claims_detector import ClaimsDetector
from src.utils.exceptions import BaseToolException 
from src.validators.input_validator import InputValidator 
from src.utils.logger import logger

# Step 12.2.1: Handle Terminal Encoding for Cross-Platform support
# Windows terminals sometimes struggle with UTF-8 unless forced
console = Console(force_terminal=True) if sys.platform == "win32" else Console()

app = typer.Typer(help="Agent AD Assessment Tool - Professional AD Auditor")
parser = BaseParser()

# --- ASCII ART BRANDING ---
def show_banner():
    banner = """
    [bold cyan]
     _    ____    _                            
    / \  |  _ \  / \   ___ ___  ___  ___ ___ 
   / _ \ | | | |/ _ \ / __/ __|/ _ \/ __/ __|
  / ___ \| |_| / ___ \\__ \__ \  __/\__ \__ \\
 /_/   \_\____/_/   \_\___/___/\___||___/___/
    [/bold cyan]
    [bold yellow]Agent AD Assessment Tool v0.1.0[/bold yellow]
    """
    console.print(banner)

# --- HELPER: PROGRESS SPINNER ---
def run_audit_simulation():
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        transient=True,
        console=console
    ) as progress:
        progress.add_task(description="[cyan]Parsing & Normalizing Input...[/cyan]", total=None)
        time.sleep(1)
        progress.add_task(description="[yellow]Running Modular Detectors...[/yellow]", total=None)
        time.sleep(1.5)
        progress.add_task(description="[magenta]Generating Final Report...[/magenta]", total=None)
        time.sleep(1)

# --- COMMANDS ---

@app.command()
def analyze(
    target_input: str = typer.Argument(..., help="Target IP, Domain or Text"),
    config: Optional[str] = typer.Option(None, "--config", "-c", help="Path to custom config.yaml"),
    input_file: Optional[str] = typer.Option(None, "--input", "-i", help="Path to input file"),
    output: str = typer.Option("output", "--output", "-o", help="Output directory"),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Enable detailed logs")
):
    """Analyze a single AD target with Phase 12 Cross-Platform Compatibility."""
    show_banner()
    logger.info(f"Command 'analyze' started", extra={"input_sample": target_input[:30]})
    
    try:
        # Step 12.1.1: Use Pathlib for platform-independent path handling
        output_path = Path(output)
        
        # Step 11.2.1: Initialize engine
        engine = AssessmentEngine(config_path=config)
        engine.register_detector(ClaimsDetector())

        # Step 8.1.1: Pre-Analysis Validation
        InputValidator.validate_target_text(target_input)
        
        # Phase 3: Input Processing
        target = parser.parse(target_input)
        
        console.print(Panel(
            f"Target ID: [bold magenta]{target.id}[/bold magenta]\n"
            f"Headline: [bold white]{target.headline}[/bold white]\n"
            f"OS Platform: [bold blue]{sys.platform.upper()}[/bold blue]"
        ))
        
        run_audit_simulation()
        
        # Phase 5: Running the Engine
        report = engine.run_all(target)
        
        # Display Session Info
        console.print(f"[bold cyan]Session ID:[/bold cyan] {report['session_id']}")
        console.print(f"[bold cyan]Execution Time:[/bold cyan] {report['execution_time']}")
        console.print(f"[bold cyan]Status:[/bold cyan] {report['status'].upper()}\n")
        
        # Results Table
        table = Table(title="Assessment Findings")
        table.add_column("Detector", style="cyan")
        table.add_column("Severity", style="bold")
        table.add_column("Findings", style="white")

        for res in report['results']:
            findings_str = "\n".join(res.findings) if res.findings else "No issues detected"
            color = "red" if res.severity == "high" else "yellow" if res.severity == "medium" else "green"
            table.add_row(res.detector_name, f"[{color}]{res.severity.upper()}[/{color}]", findings_str)
        
        console.print(table)

        if report['errors']:
            console.print("\n[bold yellow]Warnings (Partial Failures):[/bold yellow]")
            for err in report['errors']:
                console.print(f"[yellow]! {err['detector']}: {err['error']}[/yellow]")

    except BaseToolException as e:
        logger.warning(f"Validation failed: {str(e)}")
        console.print(Panel(f"[bold red]Input Error:[/bold red] {str(e)}", border_style="red"))
    except Exception as e:
        logger.critical(f"Unexpected system error: {str(e)}", exc_info=True)
        console.print(Panel(f"[bold red]Unexpected System Error:[/bold red] {str(e)}", border_style="bold red"))

@app.command()
def interactive():
    """Run in interactive mode with user prompts."""
    show_banner()
    logger.info("Interactive mode started")
    console.print("[bold blue]Starting Interactive Mode...[/bold blue]\n")
    
    raw_input = typer.prompt("Enter Target Data (IP or Text)")
    
    try:
        engine = AssessmentEngine()
        engine.register_detector(ClaimsDetector())

        InputValidator.validate_target_text(raw_input)
        processed = parser.parse(raw_input)
        
        format = typer.prompt("Select Output Format", default="json")
        
        confirm = typer.confirm(f"Do you want to start assessment on: {processed.headline}?")
        if confirm:
            run_audit_simulation()
            report = engine.run_all(processed)
            console.print(f"[bold green]✔ Done! Session: {report['session_id']}[/bold green]")
        else:
            logger.info("User cancelled assessment")
            console.print("[red]Cancelled.[/red]")
    except BaseToolException as e:
        console.print(f"[bold red]Validation Error:[/bold red] {str(e)}")

@app.command()
def version():
    """Show version info."""
    console.print("Agent AD Assessment Tool [bold cyan]v0.1.0[/bold cyan]")

if __name__ == "__main__":
    app()
