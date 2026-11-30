"""Command-line interface."""
import argparse
import json
from .http import collect


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="spectre", description="Collect HTTP metadata from a local lab.")
    parser.add_argument("target", help="Explicit loopback HTTP URL")
    args = parser.parse_args(argv)
    try:
        result = collect(args.target)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))
    return 1 if "error" in result else 0


if __name__ == "__main__":
    raise SystemExit(main())
