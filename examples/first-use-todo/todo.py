from __future__ import annotations

import argparse
import json
from pathlib import Path


def load_titles(path: Path) -> list[str]:
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save_title(title: str, path: Path) -> None:
    titles = load_titles(path)
    titles.append(title)
    path.write_text(json.dumps(titles, ensure_ascii=False) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Store todo titles in a local JSON file.")
    parser.add_argument("--file", type=Path, default=Path("todos.json"))
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="Save a title")
    add.add_argument("title")
    commands.add_parser("list", help="List saved titles")
    args = parser.parse_args()

    if args.command == "add":
        try:
            save_title(args.title, args.file)
        except ValueError as error:
            parser.error(str(error))
        print(f"Saved title {args.title!r}")
    else:
        for title in load_titles(args.file):
            print(repr(title))


if __name__ == "__main__":
    main()
