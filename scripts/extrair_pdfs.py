#!/usr/bin/env python3
from pathlib import Path
import re
import sys

from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DIRS = [ROOT / "aulas", ROOT / "literaturas"]
OUTPUT_DIR = ROOT / "extracts"


def slugify(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^\w\s.-]", "", value, flags=re.UNICODE)
    value = re.sub(r"\s+", "-", value)
    return value


def extract_pdf(path: Path) -> str:
    reader = PdfReader(str(path))
    chunks = []

    for index, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        chunks.append(f"\n\n--- Página {index} ---\n\n{text.strip()}")

    return "\n".join(chunks).strip()


def iter_pdfs(args: list[str]) -> list[Path]:
    if args:
        return [Path(arg).expanduser().resolve() for arg in args]

    pdfs = []
    for directory in DEFAULT_DIRS:
        pdfs.extend(sorted(directory.glob("*.pdf")))
    return pdfs


def main() -> int:
    pdfs = iter_pdfs(sys.argv[1:])
    OUTPUT_DIR.mkdir(exist_ok=True)

    if not pdfs:
        print("Nenhum PDF encontrado.")
        return 1

    for pdf in pdfs:
        if not pdf.exists():
            print(f"Ignorado, arquivo não encontrado: {pdf}")
            continue

        output = OUTPUT_DIR / f"{slugify(pdf.stem)}.txt"
        text = extract_pdf(pdf)
        output.write_text(text + "\n", encoding="utf-8")
        print(f"Extraído: {pdf.relative_to(ROOT)} -> {output.relative_to(ROOT)}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
