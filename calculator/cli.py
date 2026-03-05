"""Command-line interface for the calculator."""

import argparse
import sys
from typing import Optional

from .calculator import Calculator


def create_parser() -> argparse.ArgumentParser:
    """Create the argument parser."""
    parser = argparse.ArgumentParser(
        prog="calculator",
        description="A simple calculator with basic arithmetic operations.",
    )
    
    subparsers = parser.add_subparsers(dest="operation", help="Operation to perform")
    
    for op in ["add", "subtract", "multiply", "divide"]:
        op_parser = subparsers.add_parser(op, help=f"{op.capitalize()} two numbers")
        op_parser.add_argument("a", type=float, help="First number")
        op_parser.add_argument("b", type=float, help="Second number")
    
    parser.add_argument(
        "-i", "--interactive",
        action="store_true",
        help="Start interactive REPL mode"
    )
    
    return parser


def run_operation(calc: Calculator, operation: str, a: float, b: float) -> Optional[str]:
    """Run a calculator operation and return the result as a string."""
    operations = {
        "add": calc.add,
        "subtract": calc.subtract,
        "multiply": calc.multiply,
        "divide": calc.divide,
    }
    
    if operation not in operations:
        return None
    
    try:
        result = operations[operation](a, b)
        return str(result)
    except ZeroDivisionError as e:
        return f"Error: {e}"


def interactive_mode(calc: Calculator) -> None:
    """Run the calculator in interactive REPL mode."""
    print("Calculator - Interactive Mode")
    print("Operations: add, subtract, multiply, divide")
    print("Usage: <operation> <num1> <num2>")
    print("Type 'quit' or 'exit' to exit.\n")
    
    while True:
        try:
            user_input = input("calc> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        
        if not user_input:
            continue
        
        if user_input.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break
        
        parts = user_input.split()
        
        if len(parts) != 3:
            print("Error: Please enter <operation> <num1> <num2>")
            continue
        
        operation, num1_str, num2_str = parts
        operation = operation.lower()
        
        if operation not in ("add", "subtract", "multiply", "divide"):
            print(f"Error: Unknown operation '{operation}'")
            print("Available operations: add, subtract, multiply, divide")
            continue
        
        try:
            num1 = float(num1_str)
            num2 = float(num2_str)
        except ValueError:
            print("Error: Invalid number format")
            continue
        
        result = run_operation(calc, operation, num1, num2)
        print(f"Result: {result}")


def main() -> int:
    """Main entry point for the CLI."""
    parser = create_parser()
    args = parser.parse_args()
    
    calc = Calculator()
    
    if args.interactive:
        interactive_mode(calc)
        return 0
    
    if args.operation:
        result = run_operation(calc, args.operation, args.a, args.b)
        if result:
            print(result)
            return 0 if not result.startswith("Error") else 1
    
    if len(sys.argv) == 1:
        interactive_mode(calc)
        return 0
    
    parser.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
