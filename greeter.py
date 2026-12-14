#!/usr/bin/env python3
"""greeter: a tiny CLI that greets you."""

import argparse
import sys

__version__ = "1.1.0"

EXAMPLES = """\
examples:
  greeter.py              Hello, World!
  greeter.py Alice        Hello, Alice!
  greeter.py Bob -n 3     greet Bob three times
  greeter.py Eve --shout  HELLO, EVE!
"""


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Greet someone.",
        epilog=EXAMPLES,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("name", nargs="?", default="World", help="who to greet")
    parser.add_argument("-n", "--times", type=int, default=1, help="how many times to greet")
    parser.add_argument("-s", "--shout", action="store_true", help="greet in uppercase")
    parser.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    if args.times < 1:
        print("error: --times must be at least 1", file=sys.stderr)
        return 1
    message = f"Hello, {args.name}!"
    if args.shout:
        message = message.upper()
    for _ in range(args.times):
        print(message)
    return 0


if __name__ == "__main__":
    sys.exit(main())
