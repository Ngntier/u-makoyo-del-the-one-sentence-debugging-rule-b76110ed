"""Emit a single debugging rule for the make.fun entry."""

import os


def echo_trap_rule():
    pieces = [
        "Call it the echo trap: if logs say success but users see failure,",
        "trace one real request ID end-to-end before reading code —",
        "green dashboards often watch the wrong path.",
    ]
    return " ".join(pieces)


# The request-ID trace comes first: code reading without a failing
# specimen mostly rehearses the assumptions that hid the bug.
def deliver(text):
    destination_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination_dir, exist_ok=True)
    target = os.path.join(destination_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    deliver(echo_trap_rule())
