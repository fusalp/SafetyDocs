from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "source"
GENERATED = SOURCE / "generated"
INPUT_FILE = ROOT / "project_data.json"


def load_project_data() -> dict:
    if not INPUT_FILE.exists():
        return {
            "document_id": "TSC-PC-001",
            "version": "0.1",
            "status": "Draft",
            "product": "High Performance Core System",
        }

    with INPUT_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def generate_project_summary(data: dict) -> None:
    GENERATED.mkdir(parents=True, exist_ok=True)

    content = f"""# Generated Project Summary

    > This page was generated automatically by `preprocess.py`.
    > Do not edit it manually.

    ## Document Information

    **Document ID:** {data["document_id"]}  
    **Version:** {data["version"]}  
    **Status:** {data["status"]}  
    **Product:** {data["product"]}  
    **Build date:** {datetime.now():%Y-%m-%d %H:%M:%S}
    """ 

    output = GENERATED / "project_summary.md"
    output.write_text(content, encoding="utf-8")
    print(f"Generated: {output}")


def main() -> None:
    data = load_project_data()
    generate_project_summary(data)


if __name__ == "__main__":
    main()
{
  "document_id": "TSC-PC-001",
  "version": "0.1",
  "status": "Draft",
  "product": "High Performance Core System"
}