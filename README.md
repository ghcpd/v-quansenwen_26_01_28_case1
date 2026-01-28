# minitabbed

minitabbed is a small Python package that models a tab container with support for nested tab containers.
It includes a minimal tree/query API and a `TabbedContent` widget that forwards tab operations (hide/show/enable/disable) to its local tab bar.
The goal is to demonstrate how tab operations can stay scoped to the correct container even when other tab containers exist deeper in the tree.

## Setup

Create and activate a virtual environment, then install the package and test dependencies:

```bash
python -m venv .venv
. .venv/Scripts/activate
python -m pip install -U pip
python -m pip install -e .[test]
```

## Run a small demo

```bash
python -m minitabbed
```

## Run tests

```bash
python -m pytest
```
