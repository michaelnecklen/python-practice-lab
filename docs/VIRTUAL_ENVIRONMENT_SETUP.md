# Python Virtual Environment Setup

## Purpose

A virtual environment gives each Python project its own isolated interpreter and
package-installation location.

The `.venv/` directory is local machine state. It should be recreated when
needed rather than committed to Git.

## Create a New Project Environment

Enter the project directory:

    cd ~/projects/PROJECT_NAME

Create a virtual environment named `.venv`:

    python3 -m venv .venv

Activate it:

    source .venv/bin/activate

The terminal prompt should now begin with:

    (.venv)

## Verify the Active Environment

Show which Python interpreter will run:

    which python

The path should point inside the current project:

    /home/michael/projects/PROJECT_NAME/.venv/bin/python

Check Python and pip:

    python --version
    python -m pip --version

Using `python -m pip` ensures that pip belongs to the currently selected Python
interpreter.

## Open the Project in VS Code

From the project directory:

    code .

A newly opened VS Code terminal may require activation again:

    source .venv/bin/activate

## Return to an Existing Project

Enter the project directory and reactivate its environment:

    cd ~/projects/PROJECT_NAME
    source .venv/bin/activate

Verify it:

    which python

## Deactivate the Environment

When `(.venv)` appears in the prompt:

    deactivate

If Bash reports `deactivate: command not found`, no virtual environment is
currently active.

## Git Ignore Rule

Add this entry to the project’s `.gitignore` file:

    .venv/

Git should preserve the source code and setup instructions, not the generated
virtual-environment directory.

## Mental Model

    Project files      → preserved in Git
    Setup instructions → preserved in documentation
    .venv directory    → generated locally and ignored by Git