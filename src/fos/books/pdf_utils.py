from __future__ import annotations
from pathlib import Path
import pdfplumber
import re
from typing import Iterator, Dict, List, Optional

def iter_pdf_lines(pdf_path: Path) -> Iterator[str]:
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text() or ""
            for line in text.splitlines():
                yield line.strip()

def extract_rows_with_regex(
    pdf_path: Path,
    row_pattern: str,
    date_group: int,
    desc_group: int,
    amount_group: int,
    ignore_patterns: Optional[List[str]] = None,
) -> Iterator[Dict[str, str]]:
    """
    Generic line-by-line regex extractor.
    row_pattern must capture date, description, amount via the provided group indices.
    """
    rx = re.compile(row_pattern)
    ignore = [re.compile(p) for p in (ignore_patterns or [])]
    for line in iter_pdf_lines(pdf_path):
        if any(p.search(line) for p in ignore):
            continue
        m = rx.search(line)
        if not m:
            continue
        date = m.group(date_group).strip()
        desc = m.group(desc_group).strip()
        amt  = m.group(amount_group).replace(",", "").replace(" ", "")
        yield {"date": date, "desc": desc, "amount": amt}
