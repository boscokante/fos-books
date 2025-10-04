from __future__ import annotations
from pathlib import Path
from typing import Iterable, Dict
import csv, re

def iso_month(iso_date: str) -> str: 
    return iso_date[:7]

def atomic_write(path: Path, data: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(data, encoding="utf-8")
    tmp.replace(path)

def ensure_include_line(include_file: Path, rel_path: str) -> None:
    include_file.parent.mkdir(parents=True, exist_ok=True)
    line = f'include "{rel_path}"\n'
    if include_file.exists() and line in include_file.read_text(encoding="utf-8"):
        return
    with include_file.open("a", encoding="utf-8") as f:
        f.write(line)

def beancount_txn(date: str, account: str, amount: float, description: str) -> str:
    """Generate a beancount transaction entry."""
    if amount >= 0:
        return f"{date} * \"{description}\"\n  {account}  ${amount:.2f}\n  Assets:Bank:Unknown\n\n"
    else:
        return f"{date} * \"{description}\"\n  {account}  ${amount:.2f}\n  Assets:Bank:Unknown\n\n"
