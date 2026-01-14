# cli_tool

Minimal Python CLI with two commands: `greet` and `add`.

Installation

```bash
python -m pip install -e .
```

Usage

```bash
# run via entrypoint
cli-tool greet --name Mark

# or with python
python -m cli_tool greet --name Mark
```

Run tests

```bash
python -m pip install pytest
pytest -q
```

License

This project is licensed under the MIT License - see the `LICENSE` file for details.
# cli_tool — Minimal Python CLI

Small demo CLI with two commands:

- `greet NAME [--caps]` — prints a greeting
- `add NUMS...` — prints the sum of the numbers

Run examples:

```bash
python -m cli_tool greet Alice
python -m cli_tool greet Alice --caps
python -m cli_tool add 1 2 3.5
```

Run tests:

```bash
python -m pip install -r requirements.txt
pytest -q
```
