from pathlib import Path
from fos.core import get_logger, load_yaml
log = get_logger("fos.books.import.brex")

def run(config_file: Path, in_dir: Path):
    cfg = load_yaml(config_file)
    brex = cfg.get("brex", {})
    log.info(f"Importing Brex from {in_dir} with columns: {brex or '(defaults)'}")
    # TODO: parse CSVs and emit .beancount
