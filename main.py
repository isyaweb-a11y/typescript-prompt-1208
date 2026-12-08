#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — writes the formula to /output/entry.txt."""

import os

# The formula is the whole entry: role, non-negotiable constraints,
# verification loop with proof, and placeholders that make it reusable.
ENTRY = (
    "You are a senior TypeScript engineer. Build [APP: what it does, in one sentence] "
    "for [USER: who uses it] on [STACK: runtime + framework]. Rules, no exceptions: "
    "strict mode on; no `any`, no `as` casts, no `@ts-ignore`, no `!` — model every "
    "unknown with a discriminated union or a validated type. Every fallible call "
    "returns Result<T, E> or throws a named error caught at the boundary; never "
    "swallow an error, never log-and-continue. Ship [FEATURES: the list] with tests for each — one happy "
    "path, one failure, one edge case. Before you call it done, run `npm run build`, "
    "`npm run lint`, `npm test` until all three pass with zero warnings, then paste "
    "the three outputs plus the exact command to run the app. If a gate fails, fix "
    "the cause, never loosen the rule to turn red green. Variants: swap [STACK] for "
    "a CLI, an API, or a UI — the gates never change."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
