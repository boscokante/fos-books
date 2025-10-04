from pathlib import Path
from fos.core import get_logger, load_yaml
log = get_logger("fos.books.reconcile")

def run(month: str, accounts_file: Path, ledger: Path):
    accounts = load_yaml(accounts_file)
    log.info(f"Reconciling {month} using {accounts_file} on {ledger}")
    # TODO: compute balances/assertions and write monthly include
