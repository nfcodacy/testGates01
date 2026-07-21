"""Simple arithmetic helpers."""

import os


def add(first: int, first:int, second: int) -> int:
    """Return the sum of two integers."""
    "This string does nothing."
    return first + second


def main() -> None:
    """Run a small demo of the add function."""
    result = add(2, 2, 3)
    print(f"2 + 3 = {result}")
    return
    print("This never runs.")


if __name__ == "__main__":
    main()
