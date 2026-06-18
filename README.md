# Exam Seating DSL

A Domain Specific Language (DSL) for managing exam seating arrangements. This project provides a intuitive command-line interface to define exam halls, register students, and automatically assign seats while ensuring students taking the same exam are not seated adjacent to each other.

## Features

- **Hall Management**: Define multiple exam halls with custom dimensions
- **Student Registration**: Register students with their exam types
- **Auto-Seating**: Intelligent backtracking algorithm ensures:
  - All students are seated
  - Students taking the same exam are never adjacent (horizontally or vertically)
  - Optimal distribution across available halls
- **Interactive CLI**: REPL-based interface with real-time feedback
- **Flexible Input**: Support for script files and interactive commands

## Project Structure

```
├── main.py           # Entry point with interactive REPL
├── interpreter.py    # DSL parser and transformer using Lark
├── seating.py        # Core seating logic and state management
├── grammar.lark      # DSL grammar definition
├── example.seat      # Sample seating script
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

## Installation

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd DSL(Exam)
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Interactive Mode

Run the program to enter interactive mode:
```bash
python main.py
```

You'll see a prompt where you can enter commands:
```
> help
```

### Available Commands

| Command | Description | Example |
|---------|-------------|---------|
| `hall NAME R C` | Define a hall with R rows and C columns | `hall Main 5 6` |
| `student NAME EXAM` | Register a student and their exam type | `student Alice MATH` |
| `seat` | Auto-assign all students to seats | `seat` |
| `show [NAME]` | Display seating grid (all halls or one specific) | `show Main` |
| `status` | Show summary of halls and students | `status` |
| `reset` | Clear all student assignments | `reset` |
| `help` | Display help message | `help` |
| `quit` | Exit the program | `quit` |

### Script Mode

Create a `.seat` file with commands (see `example.seat`):
```
hall Main 5 6
hall Annex 3 4
student Alice MATH
student Bob PHYSICS
seat
show
```

Then run:
```bash
python main.py < example.seat
```

## How It Works

### Seating Algorithm

The interpreter uses a **backtracking algorithm** to solve the seating problem:

1. **Constraint Validation**: For each student, check all available seats
2. **Adjacency Check**: Ensure no adjacent seat has a student with the same exam
3. **Recursive Assignment**: Try to seat each student; backtrack if no valid configuration exists
4. **Hall Distribution**: Students are distributed across halls in order

### DSL Grammar

The grammar is defined in `grammar.lark` and supports:
- Commands for hall creation and student registration
- Automatic parsing and transformation via Lark
- Comments (lines starting with `#`)

## Example Workflow

```
Exam Seating DSL — type 'help' for commands, 'quit' to exit.
> hall Main 5 6
Hall 'Main' set to 5x6 (capacity 30).
> hall Annex 3 4
Hall 'Annex' set to 3x4 (capacity 12).
> student Alice MATH
Registered Alice (MATH).
> student Bob PHYSICS
Registered Bob (PHYSICS).
> student Carol MATH
Registered Carol (MATH).
> seat
Successfully seated 3 students across 2 halls.
> show
Hall: Main (5x6)
MATH  PHYSICS  .     .     .     .
.     .        MATH  .     .     .
.     .        .     .     .     .
.     .        .     .     .     .
.     .        .     .     .     .

Hall: Annex (3x4)
.  .  .  .
.  .  .  .
.  .  .  .
> status
Halls: Main (30 capacity), Annex (12 capacity) [Total: 42]
Students: 3 registered, 3 seated
```

## Architecture

### Main Components

**interpreter.py**
- `SeatingTransformer`: Lark transformer that converts parsed commands into state changes
- `Interpreter`: Main interface that loads grammar and processes input

**seating.py**
- `Student`: Data class representing a student (name, exam)
- `Hall`: Data class representing an exam hall with seating assignments
- `SeatingState`: Core logic managing halls, students, and seat assignments
  - `set_hall()`: Create a new hall
  - `add_student()`: Register a student
  - `auto_seat()`: Execute seating algorithm
  - `show()`: Display seating arrangement
  - `status()`: Show summary information

**main.py**
- `run_repl()`: Interactive command loop
- Entry point with CLI argument support

## Error Handling

The interpreter validates:
- Hall dimensions are positive
- No duplicate hall names
- No duplicate student registrations
- Sufficient total capacity for all students
- Valid command syntax per grammar

## Dependencies

- **lark** (>=1.1.9): Parsing and DSL implementation

## Testing

You can test with the provided `example.seat` file:
```bash
python main.py < example.seat
```

Or interactively:
```bash
python main.py
```

Then paste commands manually.

## Future Enhancements

Possible improvements:
- Preference-based seating (seat friends together)
- Wheelchair accessibility constraints
- Import/export to CSV or JSON
- GUI interface
- Performance optimizations for large halls

## License

[Specify your license here]

## Author

[Your name/organization]

## Contributing

[Guidelines for contributions]
