from pathlib import Path
from fos.core import get_logger
log = get_logger("fos.books.validate")

def run(ledger: Path):
    log.info(f"Validating {ledger}")
    # TODO: call beancount loader and report errors/warnings
