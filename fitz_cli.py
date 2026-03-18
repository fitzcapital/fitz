"""Installable Fitz command-line interface."""

from __future__ import annotations

import argparse
from collections.abc import Sequence


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="fitz",
        description="Fitz command-line tools.",
    )
    subcommands = parser.add_subparsers(dest="command", required=True)

    status_parser = subcommands.add_parser(
        "status",
        help="Launch the live Fitz system status dashboard.",
    )
    status_parser.set_defaults(handler=run_status)
    return parser


def _run_status_main() -> int:
    from scripts.fitz_status import main as fitz_status_main

    return fitz_status_main()


def run_status(_args: argparse.Namespace) -> int:
    return _run_status_main()


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    return int(args.handler(args) or 0)


if __name__ == "__main__":
    raise SystemExit(main())
