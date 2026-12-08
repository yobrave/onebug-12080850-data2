import json
import os
from pathlib import Path

CHECKS = [
    ("nonempty", lambda t: len(t) > 0),
    ("within_200", lambda t: len(t) <= 200),
]


def main() -> None:
    src = Path(__file__).resolve().parent / "entry.txt"
    text = src.read_text(encoding="utf-8").strip()
    failed = [name for name, rule in CHECKS if not rule(text)]
    if failed:
        raise SystemExit("gate failed: " + ", ".join(failed))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out.mkdir(parents=True, exist_ok=True)
    dest = out / "entry.txt"
    dest.write_text(text, encoding="utf-8")
    print(json.dumps({"ok": True, "chars": len(text), "dest": str(dest), "verdict": "valid"}))


if __name__ == "__main__":
    main()
