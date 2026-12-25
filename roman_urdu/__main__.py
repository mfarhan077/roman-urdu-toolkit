"""Run a local Roman Urdu parsing demo from the command line."""

from __future__ import annotations

import argparse

from .parser import parse_message


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m roman_urdu",
        description="Parse one Roman Urdu message.",
    )
    parser.add_argument("message", help="A Roman Urdu message, in quotes")
    args = parser.parse_args(argv)
    if not args.message.strip():
        parser.error("message must not be empty")

    result = parse_message(args.message).to_dict()
    for key in ("intent", "normalized", "datetime", "numbers"):
        print(f"{key}: {result[key]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
