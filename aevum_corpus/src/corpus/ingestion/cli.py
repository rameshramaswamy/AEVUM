import click
import asyncio
import os
from src.corpus.ingestion.orchestrator import IngestionOrchestrator

@click.group()
def cli():
    """AEVUM-CORPUS: Medical Knowledge Ingestion Tool."""
    pass

@cli.command()
@click.argument('path', type=click.Path(exists=True))
@click.option('--recursive', is_flag=True, help="Scan subdirectories for PDFs.")
def ingest(path, recursive):
    """Ingest PDFs or Markdown files from a directory."""
    orchestrator = IngestionOrchestrator()
    
    files_to_process = []
    if os.path.isfile(path):
        files_to_process.append(path)
    else:
        for root, _, files in os.walk(path):
            for file in files:
                if file.lower().endswith(('.pdf', '.md')):
                    files_to_process.append(os.path.join(root, file))
            if not recursive:
                break

    if not files_to_process:
        click.echo("No compatible files found.")
        return

    click.echo(f"Found {len(files_to_process)} files. Starting ingestion...")
    
    # Run the async orchestrator
    loop = asyncio.get_event_loop()
    for file_path in files_to_process:
        loop.run_until_complete(orchestrator.ingest_file(file_path))

    click.echo("Ingestion Complete.")

if __name__ == "__main__":
    cli()