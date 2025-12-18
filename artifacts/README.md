# Released Artifacts (NL → SOFL → Tests)

This folder contains the intermediate artifacts required to reproduce the paper's key claims:

1) Manually written natural-language (NL) requirements
2) Derived SOFL specifications
3) Specification-derived test cases (and oracles where applicable)

We release (a) a **fully worked example** and (b) a **template structure** for Defects4J-style bugs.
If you run the full pipeline, the generated artifacts can be cached into the same structure for complete reproducibility.

## Structure

- `demo/`: a small end-to-end example (NL requirements + SOFL spec + generated tests)
- `schema/`: JSON schemas and field descriptions
- `defects4j_v1.2_subset/`: placeholder for a representative subset release (fill with cached outputs)

See the repository root `REPRODUCIBILITY.md` for step-by-step instructions.
