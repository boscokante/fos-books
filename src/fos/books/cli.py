import typer
from pathlib import Path
from fos.core import get_logger, load_yaml, load_config

app = typer.Typer(help="FOS — Financial Operating System")
books = typer.Typer(help="ChatBooks (accounting) commands")
app.add_typer(books, name="books")

log = get_logger("fos.books")

@books.command("fava")
def cmd_fava(config: Path = typer.Option("config/fava.yaml", help="Fava config file"),
             root: Path = typer.Option("beancount/main.beancount", help="Beancount root file")):
    """Launch Fava for the current client repo."""
    # Minimal launcher: import here to avoid global import cost
    from fava.application import app as fava_app  # type: ignore
    # In a real impl, you'd call fava CLI; as a stub, print guidance:
    log.info(f"Start Fava pointed at: {root} (config: {config})")
    log.info("Tip: run `fava beancount/main.beancount` for now.")

@books.command("import-bofa")
def cmd_import_bofa(config: Path = typer.Option("config/importers.yaml", help="Importers config"),
                    in_dir: Path = typer.Option("bank_statements/converted/bofa", "--in", help="Input directory")):
    from .importers.es_bofa import run as run_bofa
    run_bofa(config, in_dir)

@books.command("import-golden1")
def cmd_import_golden1(config: Path = typer.Option("config/importers.yaml", help="Importers config"),
                       in_dir: Path = typer.Option("bank_statements/converted/golden1", "--in", help="Input directory")):
    from .importers.es_golden1 import run as run_g1
    run_g1(config, in_dir)

@books.command("import-brex")
def cmd_import_brex(config: Path = typer.Option("config/importers.yaml", help="Importers config"),
                    in_dir: Path = typer.Option("bank_statements/converted/brex", "--in", help="Input directory")):
    from .importers.brex import run as run_brex
    run_brex(config, in_dir)

@books.command("organize")
def cmd_organize(rules: Path = typer.Option("config/categorization.yaml", help="Rules YAML"),
                 out: Path = typer.Option("imports", help="Output dir for categorized entries")):
    from .organize import run as run_org
    run_org(rules, out)

@books.command("reconcile")
def cmd_reconcile(month: str = typer.Option(..., help="YYYY-MM"),
                  accounts: Path = typer.Option("config/accounts.yaml", help="Accounts YAML"),
                  ledger: Path = typer.Option("beancount/main.beancount", help="Ledger file")):
    from .reconcile import run as run_rec
    run_rec(month, accounts, ledger)

@books.command("validate")
def cmd_validate(ledger: Path = typer.Option("beancount/main.beancount", help="Ledger file")):
    from .validate import run as run_val
    run_val(ledger)

@books.command("import-bofa-pdf")
def cmd_import_bofa_pdf(
    config: Path = typer.Option("config/importers.yaml"),
    in_dir: Path = typer.Option("bank_statements/pdf/bofa", "--in"),
):
    from .importers.pdf_bofa import run as run_bofa_pdf
    run_bofa_pdf(config, in_dir)

@books.command("import-golden1-pdf")
def cmd_import_golden1_pdf(
    config: Path = typer.Option("config/importers.yaml"),
    in_dir: Path = typer.Option("bank_statements/pdf/golden1", "--in"),
):
    from .importers.pdf_golden1 import run as run_g1_pdf
    run_g1_pdf(config, in_dir)
