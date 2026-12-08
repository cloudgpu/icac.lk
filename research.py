from pathlib import Path

ROOT = Path(__file__).resolve().parent

def load_sources():
    return {p.stem: p.read_text(encoding="utf-8")
            for p in sorted((ROOT / "sources").glob("*.txt"))
            if p.stem in {"A", "B", "C"}}

def validate(brief, sources):
    if not isinstance(brief, dict):
        raise ValueError("result must be an object")
    if not isinstance(brief.get("summary"), str) or not brief["summary"].strip():
        raise ValueError("summary required")
    ids = brief.get("source_ids")
    if (not isinstance(ids, list) or not ids
            or any(not isinstance(i, str) for i in ids)
            or any(i.strip().upper() not in sources for i in ids)):
        raise ValueError("unknown or missing source ID")
    ids = [i.strip().upper() for i in ids]
    brief = {**brief, "source_ids": ids}
    if type(brief.get("needs_review")) is not bool:
        raise ValueError("review flag must be boolean")
    # Pilot: every draft needs a human editor, regardless of model flag.
    return {**brief, "needs_review": True}
