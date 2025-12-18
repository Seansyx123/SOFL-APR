# Reproducibility Guide

This repository implements **SOFL-Repairer** and provides a release format for the key intermediate artifacts required for reproduction:

- Manually written **NL requirements**
- Derived **SOFL specifications**
- Specification-derived **tests / oracles**

## Quick Start (Artifact Format)

See `artifacts/demo/atm_withdraw/` for a complete example:
- `nl_requirements.txt`
- `sofl_spec.sofl`
- `generated_tests/`

## Reproducing Paper Results (High Level)

1. Prepare benchmark checkout (e.g., Defects4J / QuixBugs) as described in the paper.
2. Run the repair pipeline scripts to generate:
   - NL requirements (if not already provided)
   - SOFL specs
   - tests / oracles
3. Cache the outputs under `artifacts/<dataset>/<project>/<bug_id>/` so others can re-run and verify intermediate artifacts.

## Notes on Determinism

LLM outputs can vary. To support reproducibility:
- we recommend **caching** generated artifacts in `artifacts/`
- we record model name/version, temperature, and prompt templates used for each run

## What is included in this release?

- An end-to-end demo artifact (`artifacts/demo/`)
- Artifact schemas (`artifacts/schema/`)
- A template folder for releasing a Defects4J subset (`artifacts/defects4j_v1.2_subset/`)

To fully satisfy artifact availability requirements for a given paper submission,
populate the subset folder with the released bug IDs and their artifacts.
