"""Check the final draft's classroom acceptance contract, without model access."""
import json
from research import ROOT, load_sources, validate


def main():
    try:
        sources = load_sources()
        if set(sources) != {"A", "B", "C"}:
            raise ValueError("expected exactly sources A, B, C")
        draft = json.loads((ROOT / "draft.json").read_text(encoding="utf-8"))
        draft = validate(draft, sources)
        ids = draft["source_ids"]
        if len(ids) != 3 or set(ids) != {"A", "B", "C"}:
            raise ValueError("final draft must cite A, B and C exactly once in source_ids")
        if draft["needs_review"] is not True:
            raise ValueError("final draft must require human review")
    except (OSError, ValueError, TypeError, KeyError) as exc:
        raise SystemExit(f"FAIL: {exc}") from exc
    print("PASS: draft structure, complete source-ID set and human-review flag")
    print("NEXT: verify claims against A/B/C and inspect tool trace for a live run.")
    print("This check does not establish factual correctness or live inference.")


if __name__ == "__main__":
    main()
