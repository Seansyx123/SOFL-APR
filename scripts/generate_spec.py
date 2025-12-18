#!/usr/bin/env python3
"""Generate a SOFL specification from NL requirements.

This is a thin wrapper around the prompting code used in the paper. It is designed to:
- take `--nl` as input (path to nl_requirements.txt)
- write `--out` (path to sofl_spec.sofl)
- optionally record metadata (model name/version, temperature, prompt file)

Note: This script is provided as a reproducibility hook. Adjust it to your environment
and model API credentials.
"""

import argparse, json, pathlib

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nl", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--meta_out", default=None)
    args = ap.parse_args()

    nl_text = pathlib.Path(args.nl).read_text(encoding="utf-8")

    # TODO: call your spec-generation routine here.
    # For now we write a placeholder to show the expected output file.
    sofl_spec = "%% TODO: generated SOFL spec\n" + nl_text

    pathlib.Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(args.out).write_text(sofl_spec, encoding="utf-8")

    if args.meta_out:
        meta = {"nl_path": args.nl}
        pathlib.Path(args.meta_out).write_text(json.dumps(meta, indent=2), encoding="utf-8")

if __name__ == "__main__":
    main()
