import argparse
import json
import sys

from .core import count_text


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="wordcount",
        description="Count words, lines, and characters in text.",
    )
    parser.add_argument("file", nargs="?", help="text file (defaults to stdin)")
    parser.add_argument("--lines", action="store_true", help="include line count")
    parser.add_argument("--characters", action="store_true", help="include character count")
    parser.add_argument("--json", action="store_true", help="output JSON")
    return parser


def main() -> int:
    args = build_parser().parse_args()

    try:
        if args.file:
            with open(args.file, "r", encoding="utf-8") as handle:
                text = handle.read()
        else:
            text = sys.stdin.read()
    except OSError as error:
        print(f"wordcount: {error}", file=sys.stderr)
        return 1

    counts = count_text(text)

    if args.json:
        print(json.dumps(counts, ensure_ascii=False))
        return 0

    if args.lines:
        print(f"Lines: {counts['lines']}")
    print(f"Words: {counts['words']}")
    if args.characters:
        print(f"Characters: {counts['characters']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
