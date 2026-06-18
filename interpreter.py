from __future__ import annotations

from pathlib import Path

from lark import Lark, Transformer

from seating import SeatingState


class SeatingTransformer(Transformer):
    def __init__(self, state: SeatingState) -> None:
        super().__init__()
        self.state = state
        self.output: list[str] = []

    def hall_cmd(self, items: list) -> None:
        name = str(items[0])
        rows, cols = int(items[1]), int(items[2])
        self.output.append(self.state.set_hall(name, rows, cols))

    def student_cmd(self, items: list) -> None:
        name, exam = str(items[0]), str(items[1])
        self.output.append(self.state.add_student(name, exam))

    def seat_cmd(self, _items: list) -> None:
        self.output.append(self.state.auto_seat())

    def show_cmd(self, items: list) -> None:
        hall_name = str(items[0]) if items else None
        self.output.append(self.state.show(hall_name))

    def status_cmd(self, _items: list) -> None:
        self.output.append(self.state.status())

    def reset_cmd(self, _items: list) -> None:
        self.output.append(self.state.reset())

    def NAME(self, token) -> str:
        return str(token)

    def EXAM(self, token) -> str:
        return str(token)

    def INT(self, token) -> int:
        return int(token)


class Interpreter:
    def __init__(self, grammar_path: str | Path | None = None) -> None:
        if grammar_path is None:
            grammar_path = Path(__file__).with_name("grammar.lark")
        self.parser = Lark.open(grammar_path, parser="lalr", maybe_placeholders=False)
        self.state = SeatingState()

    def run(self, source: str) -> list[str]:
        tree = self.parser.parse(source)
        transformer = SeatingTransformer(self.state)
        transformer.transform(tree)
        return transformer.output

    def run_file(self, path: str | Path) -> list[str]:
        return self.run(Path(path).read_text(encoding="utf-8"))
