from pathlib import Path
from fos.core import get_logger, load_yaml
log = get_logger("fos.books.import.bofa")

def run(config_file: Path, in_dir: Path):
    cfg = load_yaml(config_file)
    bofa = cfg.get("bofa", {})
    log.info(f"Importing BoFA from {in_dir} with columns: {bofa or '(defaults)'}")
    # TODO: parse CSVs and emit .beancount into imports/ + monthly includes
