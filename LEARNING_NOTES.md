# Python Practice Lab Learning Notes

## Exercise 01 — Storage Converter

### Python REPL

REPL means Read–Eval–Print Loop:

1. Read the entered expression.
2. Evaluate the expression.
3. Print the resulting value.
4. Loop back and wait for another expression.

### Entering and Leaving the Python REPL

From the Bash terminal, start Python:

```bash
python
```

The prompt changes from Bash:

```text
(.venv) michael@Serval:~/projects/python-practice-lab$
```

to the Python REPL:

```text
>>>
```

At `>>>`, enter Python statements rather than Bash commands.

Import the function from the local file:

```python
>>> from storage_converter import bytes_to_kib
```

- `storage_converter` refers to `storage_converter.py`.
- Python module names omit the `.py` extension.
- The import makes `bytes_to_kib` available in the current REPL session.

Call the function and create a receiving variable:

```python
>>> converted_size = bytes_to_kib(2048)
```

- `2048` is the argument supplied at the call site.
- `byte_count` is the parameter that receives `2048`.
- `byte_count / 1024` performs the conversion.
- The division operation produces the float `2.0`.
- `return` sends `2.0` back to the caller.
- The assignment creates the variable `converted_size`.
- `converted_size` stores the returned float `2.0`.

Inspect the value and its type:

```python
>>> converted_size
2.0
>>> type(converted_size)
<class 'float'>
```

Exit the REPL and return to Bash:

```python
>>> exit()
```

The temporary REPL variable disappears when the Python process ends. The
function remains preserved in `storage_converter.py`.

## Session 01 Summary — One Function and Its Returned Value

### What I Built

- Created the separate `python-practice-lab` project.
- Created and activated a project-specific virtual environment.
- Initialized a Git repository on branch `main`.
- Created `storage_converter.py`, its future test file, and project
  documentation.
- Defined `bytes_to_kib(byte_count)` to convert bytes into kibibytes.

### The Complete Logic Chain

```text
storage_converter.py
→ defines bytes_to_kib()
→ REPL imports bytes_to_kib
→ caller supplies 2048
→ parameter byte_count receives 2048
→ function calculates 2048 / 1024
→ function returns 2.0
→ assignment creates converted_size
→ converted_size stores 2.0
```

### Important Distinctions

- `storage_converter` refers to the local file `storage_converter.py`.
- `bytes_to_kib` is the function defined inside that file.
- `2048` is the argument supplied by the caller.
- `byte_count` is the parameter receiving that argument.
- `converted_size = bytes_to_kib(2048)` is an assignment statement.
- `converted_size` is a programmer-chosen variable created when the assignment
  executes; it is not a standard-library or REPL command.
- Python evaluates the function call on the right side first, then assigns its
  returned value to the name on the left side.
- The REPL executes real Python inside a temporary interactive workspace.
- REPL variables disappear when that Python process exits, while code saved in
  `.py` files remains.

### Learning Process

- No new name should appear without identifying who created it, what it refers
  to, where it exists, when it is created, and how long it remains available.
- Code comments explain the reusable function.
- `LEARNING_NOTES.md` preserves detailed examples and personal understanding.
- Git will preserve the code, notes, and checkpoint history together.
- “Slow down” means fewer new concepts, not the same information delivered more
  slowly.
- The lab cycle is:

  ```text
  Build → run → trace → document → laugh → continue
  ```

### Supplied Input Versus Generated Actual Result

In this test:

```python
actual = bytes_to_kib(2048)
expected = 2.0
```

- `2048` is the controlled input supplied by the test designer.
- `2.0` is the expected result supplied by the test designer.
- `actual` is not supplied directly.
- The real `bytes_to_kib()` function calculates `2048 / 1024`.
- The function returns `2.0`, and `actual` receives that returned value.
- `assertEqual(actual, expected)` compares the live production result with the
  specified requirement.

The test supplies the problem and the expected answer. Production code must
perform the operation that connects them.

### Proving That the Test Can Detect a Failure

I temporarily changed:

```python
expected = 2.0
```

to:

```python
expected = 3.0
```

Production code still calculated and returned `2.0`, so the assertion became:

```text
assertEqual(2.0, 3.0)
```

The test reported:

```text
AssertionError: 2.0 != 3.0
FAILED (failures=1)
```

This intentional failure proved that the test detects a disagreement between
the actual production result and the expected requirement.

After restoring `expected = 2.0`, the test passed again.

### Compilation Versus Behavioral Testing

- Python automatically compiles source code into bytecode when running or
  importing it.
- Running `py_compile` separately is optional; Python does not require this
  manual step before `unittest`.
- `py_compile` provides a focused syntax and indentation check without running
  the test.
- `unittest` imports and executes the code, then checks its behavior.
- `expected = 3.0` passed compilation because it was valid Python syntax.
- The test failed at runtime because `2.0` did not equal `3.0`.
- This lab uses `py_compile` during final pre-commit verification as an
  additional, inexpensive check.
