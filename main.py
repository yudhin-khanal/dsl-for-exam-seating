from __future__ import annotations

import sys
from pathlib import Path

from interpreter import Interpreter


HELP = """
Exam Seating DSL
----------------
Commands:
  hall NAME R C       Define a named hall with R rows and C columns
  student NAME EXAM   Register a student and their exam
  seat                Auto-assign seats across all halls
  show [NAME]         Print seating grid (all halls, or one hall)
  status              Print halls and student summary
  reset               Clear students and assignments
  help                Show this message
  quit                Exit

Examples:
  hall Main 5 6
  hall Annex 3 4
  student Alice MATH
  student Bob PHY
  seat
  show
  show Main
"""


def run_repl(interpreter: Interpreter) -> None:
    print("Exam Seating DSL — type 'help' for commands, 'quit' to exit.")
    while True:
        try:
            line = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not line:
            continue
        if line.lower() in {"quit", "exit"}:
            break
        if line.lower() == "help":
            print(HELP)
            continue

        try:
            for message in interpreter.run(line + "\n"):
                print(message, end="" if message.endswith("\n") else "\n")
        except Exception as exc:
            print(f"Error: {exc}")


def main() -> None:
    interpreter = Interpreter()

    if len(sys.argv) > 1:
        script_path = Path(sys.argv[1])
        if not script_path.is_file():
            print(f"File not found: {script_path}", file=sys.stderr)
            sys.exit(1)
        for message in interpreter.run_file(script_path):
            print(message, end="" if message.endswith("\n") else "\n")
        return

    run_repl(interpreter)


if __name__ == "__main__":
    main()
