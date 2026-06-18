from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Student:
    name: str
    exam: str


@dataclass
class Hall:
    name: str
    rows: int
    cols: int
    assignments: dict[tuple[int, int], Student] = field(default_factory=dict)

    @property
    def capacity(self) -> int:
        return self.rows * self.cols

    @property
    def seated(self) -> bool:
        return bool(self.assignments)


class SeatingState:
    def __init__(self) -> None:
        self.halls: dict[str, Hall] = {}
        self.students: list[Student] = []
        self.seated = False

    def _total_capacity(self) -> int:
        return sum(hall.capacity for hall in self.halls.values())

    def set_hall(self, name: str, rows: int, cols: int) -> str:
        if rows < 1 or cols < 1:
            return "Hall dimensions must be positive integers."
        if name in self.halls:
            return f"Hall '{name}' already exists."
        self.halls[name] = Hall(name, rows, cols)
        self.seated = False
        return f"Hall '{name}' set to {rows}x{cols} (capacity {rows * cols})."

    def add_student(self, name: str, exam: str) -> str:
        if any(student.name == name for student in self.students):
            return f"Student '{name}' is already registered."
        self.students.append(Student(name, exam))
        for hall in self.halls.values():
            hall.assignments.clear()
        self.seated = False
        return f"Registered {name} ({exam})."

    def _neighbors(self, hall: Hall, row: int, col: int) -> list[tuple[int, int]]:
        candidates = [
            (row - 1, col),
            (row + 1, col),
            (row, col - 1),
            (row, col + 1),
        ]
        return [
            (r, c)
            for r, c in candidates
            if 0 <= r < hall.rows and 0 <= c < hall.cols
        ]

    def _can_place(self, hall: Hall, row: int, col: int, exam: str) -> bool:
        if (row, col) in hall.assignments:
            return False
        for nr, nc in self._neighbors(hall, row, col):
            neighbor = hall.assignments.get((nr, nc))
            if neighbor is not None and neighbor.exam == exam:
                return False
        return True

    def _all_seats(self, hall: Hall) -> list[tuple[int, int]]:
        return [
            (row, col)
            for row in range(hall.rows)
            for col in range(hall.cols)
        ]

    def _hall_order(self) -> list[Hall]:
        return list(self.halls.values())

    def _solve(self, index: int) -> bool:
        if index == len(self.students):
            return True

        student = self.students[index]
        for hall in self._hall_order():
            for row, col in self._all_seats(hall):
                if not self._can_place(hall, row, col, student.exam):
                    continue
                hall.assignments[(row, col)] = student
                if self._solve(index + 1):
                    return True
                del hall.assignments[(row, col)]
        return False

    def auto_seat(self) -> str:
        if not self.halls:
            return "No halls defined. Use: hall NAME ROWS COLS"
        if not self.students:
            return "No students registered."
        total_capacity = self._total_capacity()
        if len(self.students) > total_capacity:
            return (
                f"Cannot seat {len(self.students)} students — "
                f"total capacity across all halls is {total_capacity}."
            )

        for hall in self.halls.values():
            hall.assignments.clear()
        if not self._solve(0):
            self.seated = False
            return "No valid seating arrangement found."

        self.seated = True
        hall_summary = ", ".join(
            f"{hall.name}: {len(hall.assignments)}/{hall.capacity}"
            for hall in self._hall_order()
        )
        return (
            f"Seated {len(self.students)} student(s) successfully "
            f"({hall_summary})."
        )

    def _format_hall(self, hall: Hall) -> str:
        lines: list[str] = [f"=== Hall '{hall.name}' ({hall.rows}x{hall.cols}) ==="]
        for row in range(hall.rows):
            cells: list[str] = []
            for col in range(hall.cols):
                student = hall.assignments.get((row, col))
                if student is None:
                    cells.append("[---]")
                else:
                    cells.append(f"[{student.name}/{student.exam}]")
            lines.append(f"Row {row + 1}: " + " ".join(cells))
        return "\n".join(lines)

    def show(self, hall_name: str | None = None) -> str:
        if not self.halls:
            return "No halls defined. Use: hall NAME ROWS COLS"
        if not self.seated:
            return "Students are not seated yet. Run: seat"

        if hall_name is not None:
            hall = self.halls.get(hall_name)
            if hall is None:
                return f"Hall '{hall_name}' not found."
            return self._format_hall(hall)

        return "\n\n".join(self._format_hall(hall) for hall in self._hall_order())

    def status(self) -> str:
        if not self.halls:
            return "No halls defined. Use: hall NAME ROWS COLS"

        lines = [
            f"Halls: {len(self.halls)} (total capacity {self._total_capacity()})"
        ]
        for hall in self._hall_order():
            count = len(hall.assignments) if self.seated else 0
            lines.append(
                f"  {hall.name}: {hall.rows}x{hall.cols}, "
                f"capacity {hall.capacity}, seated {count}"
            )
        lines.append(f"Students: {len(self.students)}")
        lines.append(f"Seated: {'yes' if self.seated else 'no'}")
        return "\n".join(lines)

    def reset(self) -> str:
        hall_count = len(self.halls)
        self.students.clear()
        for hall in self.halls.values():
            hall.assignments.clear()
        self.seated = False
        if hall_count == 0:
            return "Reset complete. No halls defined."
        names = ", ".join(h.name for h in self._hall_order())
        return f"Reset complete. Halls remain: {names}."
