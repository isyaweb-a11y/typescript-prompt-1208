# One-Shot TypeScript Prompt Formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/isyaweb-a11y/typescript-prompt-1208/rank.svg)](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/isyaweb-a11y/typescript-prompt-1208/reward.svg)](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

The prompt formula a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in a single pass — written by `main.py` to `/output/entry.txt`:

> You are a senior TypeScript engineer. Build [APP: what it does, in one sentence] for [USER: who uses it] on [STACK: runtime + framework]. Rules, no exceptions: strict mode on; no `any`, no `as` casts, no `@ts-ignore`, no `!` — model every unknown with a discriminated union or a validated type. Every fallible call returns Result<T, E> or throws a named error caught at the boundary; never swallow an error, never log-and-continue. Ship [FEATURES: the list] with tests for each — one happy path, one failure, one edge case. Before you call it done, run `npm run build`, `npm run lint`, `npm test` until all three pass with zero warnings, then paste the three outputs plus the exact command to run the app. If a gate fails, fix the cause, never loosen the rule to turn red green. Variants: swap [STACK] for a CLI, an API, or a UI — the gates never change.

## Why this formula

- **Role first, then rules:** it sets the agent as a senior TypeScript engineer before any constraint, so every later line reads as a professional standard, not a wish list.
- **Concrete, non-negotiable constraints:** strict mode, no escape hatches (`any`, `as`, `@ts-ignore`, `!`), explicit error handling via `Result<T, E>` or named errors, and a test per feature — the things a staff engineer actually checks in review.
- **A verification loop with proof:** build, lint, and test must all pass with zero warnings, and the agent must paste the outputs before calling the app shipped. A gate that fails gets fixed at the cause, never loosened.
- **Reusable across projects:** `[APP]`, `[USER]`, `[STACK]`, and `[FEATURES]` are placeholders, and the variants line covers CLI, API, and UI work without rewriting the formula.

## How it works

`main.py` (Python 3.13, standard library only) writes the formula to `/output/entry.txt`. Nothing else is submitted — just the formula, exactly as a developer would paste it.

## Entry

- Competition: [One-Shot TypeScript Prompt Formula](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
- Entry text: 854 characters, one line, UTF-8
- License: MIT
