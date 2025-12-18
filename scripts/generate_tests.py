#!/usr/bin/env python3
"""Generate tests/oracles from a SOFL specification.

This script is a reproducibility hook. In the paper, tests are generated based on
valid / invalid / boundary inputs derived from pre/post conditions.

Inputs:
- --spec: path to sofl_spec.sofl
- --out_dir: directory to write generated tests

"""

import argparse, pathlib

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--out_dir", required=True)
    args = ap.parse_args()

    spec_text = pathlib.Path(args.spec).read_text(encoding="utf-8")

    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    # TODO: call your test generation routine here.
    # Placeholder test file to show expected output format.
    (out_dir / "GeneratedSpecTests.java").write_text(
        "// TODO: generated tests from spec\n// Spec excerpt:\n// " + spec_text[:200].replace("\n","\n// "),
        encoding="utf-8"
    )

if __name__ == "__main__":
    main()
