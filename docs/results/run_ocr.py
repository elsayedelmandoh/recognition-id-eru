"""Run the app's OCR and field parsing over the synthetic samples in docs/samples/.

Every image under docs/samples is passed through the same code path the Streamlit
app uses (extract_text -> parse_fields), and the run writes:

  docs/results/ocr_output.txt  the raw Tesseract text for each sample
  docs/results/extracted.csv   the fields the parser pulled out of that text

Usage:  TESSDATA_PREFIX=/path/to/tessdata python3 docs/results/run_ocr.py
"""
import csv
import os
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from main import extract_text, parse_fields  # noqa: E402

SAMPLES = sorted((ROOT / "docs" / "samples").glob("*.png"))
OUT = ROOT / "docs" / "results"


def main():
    rows = []
    blocks = []
    for path in SAMPLES:
        image = Image.open(path)
        text = extract_text(image)
        name, university, faculty, id_value = parse_fields(text)
        blocks.append(f"### {path.name}\n\n{text.rstrip()}\n")
        rows.append({
            "sample": path.name,
            "name": name.strip(),
            "university": university,
            "faculty": faculty,
            "id": id_value,
        })
        print(f"{path.name}: {name.strip()} | {university} | {faculty} | {id_value}")

    (OUT / "ocr_output.txt").write_text("\n".join(blocks), encoding="utf-8")
    with open(OUT / "extracted.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["sample", "name", "university", "faculty", "id"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {OUT/'ocr_output.txt'} and {OUT/'extracted.csv'}")


if __name__ == "__main__":
    main()
