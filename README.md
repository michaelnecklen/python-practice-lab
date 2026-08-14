# Python Practice Lab

## Purpose

Python Practice Lab contains small programs that reinforce one programming
connection at a time. The lab separates concepts that became difficult to trace
when several appeared together in a larger project.

Virtual-environment creation and activation are documented in
[`docs/VIRTUAL_ENVIRONMENT_SETUP.md`](docs/VIRTUAL_ENVIRONMENT_SETUP.md).

## Learning Process

Each exercise follows this cycle:

Build → run → trace → document → laugh → continue

New names, values, and environment boundaries are identified before the next
concept is introduced.

## Exercise 01 — Storage Converter

`storage_converter.py` currently defines `bytes_to_kib()`, a small function that
converts a byte count into kibibytes.

This exercise reinforces:

- Function definitions
- Parameters and arguments
- Arithmetic conversion
- Returned values
- Assignment statements
- Receiving variables
- Python REPL usage
- Code comments and learning documentation

## Verification

Check Python syntax:

`python -m py_compile storage_converter.py`

Run the automated test suite:

`python -m unittest discover -s tests -v`

The current test verifies that `2048` bytes produces `2.0` kibibytes.
