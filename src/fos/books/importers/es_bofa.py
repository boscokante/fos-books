from __future__ import annotations
from pathlib import Path
from typing import Dict
from fos.core import get_logger, load_yaml
from ..utils import ensure_include_line
# Your packaged importer
from tools.importers import ofx_importer_8368  # BoFA checking

log = get_logger("fos.books.import.es_bofa")

def run(config_file: Path, in_dir: Path):
    cfg: Dict = load_yaml(config_file)
    bcfg: Dict = cfg.get("bofa", {})
    gcfg: Dict = cfg.get("general", {})

    input_glob = bcfg.get("input_glob", str(in_dir) + "/*.ofx")
    account = bcfg.get("account", "Assets:Bank:BoFA:Checking")
    out_dir = Path(gcfg.get("output_dir", "imports"))
    include_dir = Path(gcfg.get("include_file_dir", "beancount/includes"))

    out_dir.mkdir(parents=True, exist_ok=True)
    include_dir.mkdir(parents=True, exist_ok=True)

    count = 0
    months = set()

    # For each OFX file, call your importer.
    # Adjust call signature if your importer uses a different API.
    for ofx_path in sorted(Path().glob(input_glob)):
        # Example API — if your module exposes `import_file(...)`:
        #   tx_month, out_file = ofx_importer_8368.import_file(
        #       ofx=str(ofx_path), account=account, out_dir=str(out_dir))
        #
        # If your importer exposes a `main(argv)` style entry, use that instead (see next adapter).

        # --- BEGIN: generic "main(argv)" fallback (works even if only a CLI exists) ---
        if hasattr(ofx_importer_8368, "main"):
            # Design your ES CLI to accept: --ofx, --account, --out
            argv = ["--ofx", str(ofx_path), "--account", account, "--out", str(out_dir)]
            ofx_importer_8368.main(argv)  # type: ignore[attr-defined]
        else:
            # If you have a function, prefer it (rename as needed):
            # ofx_importer_8368.import_file(str(ofx_path), account, str(out_dir))
            raise RuntimeError("ofx_importer_8368 has no callable API found. Expose main([...]) or import_file(...)")
        # --- END fallback ---

        # Derive month & include (your ES importer should have written something like imports/YYYY-MM_bofa.beancount)
        # If your importer names files differently, adapt the pattern below.
        # We scan for newest file in out_dir after each run and include it.
        newest = max(out_dir.glob("*.beancount"), key=lambda p: p.stat().st_mtime)
        mo = newest.stem[:7]  # expects YYYY-MM_prefix.beancount
        months.add(mo)
        count += 1

    for mo in months:
        include_file = include_dir / f"{mo}.beancount"
        # Relative include path from beancount/ folder:
        rel = f"../{(out_dir / f'{mo}_bofa.beancount').as_posix()}"
        if not (out_dir / f"{mo}_bofa.beancount").exists():
            # fallback: include the newest that begins with mo
            matches = list(out_dir.glob(f"{mo}*.beancount"))
            if matches:
                rel = f"../{matches[0].as_posix()}"
        ensure_include_line(include_file, rel)

    log.info(f"BoFA: processed {count} OFX file(s), updated {len(months)} monthly include(s).")
