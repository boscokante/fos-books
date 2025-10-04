from pathlib import Path
from fos.core import get_logger, load_yaml
log = get_logger("fos.books.organize")

def run(rules_file: Path, out_dir: Path):
    rules = load_yaml(rules_file)
    out_dir.mkdir(parents=True, exist_ok=True)
    log.info(f"Organizing with {rules_file} into {out_dir}")
    # TODO: apply rules to imported entries and write categorized .beancount
