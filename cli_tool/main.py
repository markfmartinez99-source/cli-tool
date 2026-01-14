"""CLI implementation for the simple demo tool."""

from __future__ import annotations

import argparse
from typing import Iterable, List

from . import __version__


def do_greet(name: str, caps: bool = False) -> str:
    if caps:
        return f"HELLO, {name.upper()}!"
    return f"Hello, {name}!"


def do_add(numbers: Iterable[float]) -> float:
    return sum(numbers)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="cli_tool", description="Small example CLI")
    parser.add_argument("--version", action="version", version=__version__)

    sub = parser.add_subparsers(dest="command", required=True)

    p_greet = sub.add_parser("greet", help="Greet someone")
    p_greet.add_argument("name", nargs="?", help="Name to greet")
    p_greet.add_argument("--name", "-n", dest="name", help="Name to greet")
    p_greet.add_argument("--caps", action="store_true", help="Uppercase greeting")

    p_add = sub.add_parser("add", help="Sum numbers")
    p_add.add_argument("numbers", nargs="+", type=float, help="Numbers to sum")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "greet":
        if not args.name:
            parser.error("the greet command requires a name (positional or --name)")
        print(do_greet(args.name, args.caps))
        return 0

    if args.command == "add":
        result = do_add(args.numbers)
        print(result)
        return 0

    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
