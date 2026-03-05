# Simple Calculator

A simple calculator app in Python with CLI support.

## Features

- Basic arithmetic operations: add, subtract, multiply, divide
- Interactive REPL mode
- Single-shot command-line mode
- Clean integer output for whole numbers (e.g., `6` instead of `6.0`)

## Installation

```bash
# Clone the repository
git clone https://github.com/aleksandra-eliseai/integrations_calculator_test.git
cd integrations_calculator_test

# Install in development mode
pip install -e .

# Or install with dev dependencies for testing
pip install -e ".[dev]"
```

## Usage

### Interactive Mode

Run the calculator in interactive REPL mode:

```bash
python -m calculator
# or
calculator -i
```

Example session:
```
calc> add 5 3
Result: 8
calc> multiply 4 7
Result: 28
calc> divide 10 3
Result: 3.3333333333333335
calc> quit
Goodbye!
```

### Single-Shot Mode

Run a single calculation from the command line:

```bash
python -m calculator add 2 3      # Output: 5
python -m calculator subtract 10 4  # Output: 6
python -m calculator multiply 3 7   # Output: 21
python -m calculator divide 15 3    # Output: 5
```

## Development

### Running Tests

```bash
pytest
```

### Project Structure

```
calculator/
├── __init__.py      # Package initialization
├── __main__.py      # Module entry point
├── calculator.py    # Calculator class with operations
└── cli.py           # Command-line interface
tests/
├── __init__.py
└── test_calculator.py  # Unit tests
```

## License

MIT
