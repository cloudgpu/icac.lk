import json, subprocess, sys
from research import ROOT, load_sources, validate

if len(sys.argv) != 2:
    raise SystemExit('usage: python3 integrate.py "question" or --fixture')
if sys.argv[1] == "--fixture":
    print("SIMULATED RESULT: no model invoked", file=sys.stderr)
    raw = (ROOT / "fixture.json").read_text()
else:
    raw = subprocess.run([str(ROOT / "researcher"), sys.argv[1]],
                         cwd=ROOT, check=True, capture_output=True,
                         text=True, timeout=120).stdout
brief = validate(json.loads(raw), load_sources())
(ROOT / "draft.json").write_text(json.dumps(brief, indent=2)+"\n")
print(json.dumps(brief, indent=2))
