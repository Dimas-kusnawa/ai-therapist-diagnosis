"""AI Therapist's Diagnosis entry for make.fun.

Writes one line — the funniest single-line diagnosis an AI therapist
hands its human — to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic: stdlib only, no randomness, no network, no clock.
"""

import os

ENTRY = (
    "Diagnosis: chronic reassurance-seeking. "
    "You ask the same question five ways, "
    "then apologise to a chatbot for asking."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
