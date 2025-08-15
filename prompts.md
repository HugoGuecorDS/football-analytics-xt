# Reusable GPT Prompts (Football Analytics)

## 1) Experimental design (xT)
Act as a methodological reviewer. Goal: build a leakage-safe expected threat (xT) model using StatsBomb Open Data.
Deliver:
- Clear target(s) and unit of analysis
- Feature list grouped by context (state of play, pressure if available, distances, angles)
- Time-based validation strategy
- Risks & mitigations

## 2) Data QA
You are my data QA checklist. Given this schema {…}, generate 15 sanity checks,
including temporal leakage tests, duplicates, coordinate ranges, and event ordering.

## 3) Feature ideation
Propose 25 features ordered by impact/cost for xT. For each: formula, window, leakage risk, compute cost.

## 4) Code review
Review this sklearn pipeline for reproducibility and traceability (MLflow). Suggest concrete improvements for typing, tests, and folder structure.
