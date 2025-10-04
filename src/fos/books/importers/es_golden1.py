from __future__ import annotations
from pathlib import Path
from typing import Dict
from fos.core import get_logger, load_yaml
from ..utils import ensure_include_line
# 1) If you have a golden1 module:
# from tools.importers import ofx_importer_golden1 as es_g1
# 2) If not, reuse a generic OFX importer from ES (e.g., ofx_convert + your writer)
#    or keep this as a copy of es_bofa but import a different module.

from tools.importers import ofx_importer_8368 as es_g1  # TEMP: replace with your real Golden1 importer when ready

log = get_logger("fos.books.import.es_golden1")

def run(config_file: Path, in_dir: Path):
    cfg: Dict = load_yaml(config_file)
    g1: Dict = cfg.get("golden1", {})
    gcfg: Dict = cfg.get("general", {})

    input_glob = g1.get("input_glob", str(in_dir) + "/*.ofx")
    account = g1.get("account", "Assets:Bank:Golden1:Checking")
    out_dir = Path(gcfg.get("output_dir", "imports"))
    include_dir = Path(gcfg.get("include_file_dir", "beancount/includes"))

    out_dir.mkdir(parents=True, exist_ok=True)
    include_dir.mkdir(parents=True, exist_ok=True)

    count = 0
    months = set()

    for ofx_path in sorted(Path().glob(input_glob)):
        if hasattr(es_g1, "main"):
            argv = ["--ofx", str(ofx_path), "--account", account, "--out", str(out_dir)]
            es_g1.main(argv)  # type: ignore
        else:
            # es_g1.import_file(str(ofx_path), account, str(out_dir))
            raise RuntimeError("Golden1 importer needs a callable API (main([...]) or import_file(...))")

        newest = max(out_dir.glob("*.beancount"), key=lambda p: p.stat().st_mtime)
        mo = newest.stem[:7]
        months.add(mo)
        count += 1

    for mo in months:
        include_file = include_dir / f"{mo}.beancount"
        rel = f"../{(out_dir / f'{mo}_golden1.beancount').as_posix()}"
        if not (out_dir / f"{mo}_golden1.beancount").exists():
            matches = list(out_dir.glob(f"{mo}*.beancount"))
            if matches:
                rel = f"../{matches[0].as_posix()}"
        ensure_include_line(include_file, rel)

    log.info(f"Golden1: processed {count} OFX file(s), updated {len(months)} monthly include(s).")
