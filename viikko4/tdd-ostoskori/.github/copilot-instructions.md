# Copilot instructions

## Project overview

This is a small Python TDD exercise for a shopping cart (`Ostoskori`). The
domain model is split into:

- `Tuote`: a product with a Finnish name and integer price in euros.
- `Ostos`: one product line in a cart. It starts with quantity `1`, calculates
  its line total, and prevents quantity from becoming negative.
- `Ostoskori`: the aggregate that owns cart lines and exposes cart operations.
  Several methods are currently intentionally skeletal; implement them while
  preserving the existing public API.

The code is a flat `src` layout. Modules import each other as top-level modules
(for example, `from tuote import Tuote`), and the tests currently rely on
pytest's import path setup rather than an installed package. `src/index.py` is
only a placeholder.

## Commands

Run commands from the `tdd-ostoskori` project directory:

```powershell
# Run all tests
uv run pytest -q

# Run one test
uv run pytest src/tests/ostoskori_test.py::TestOstoskori::test_ostoskorin_hinta_ja_tavaroiden_maara_alussa -q
```

The project requires Python 3.14 (`.python-version`) and declares pytest in the
`dev` dependency group in `pyproject.toml`. No build or lint command is
configured in this project.

## Conventions

- Keep the Finnish public names and method names (`lisaa_tuote`,
  `poista_tuote`, `tyhjenna`, `ostokset`, `lukumaara`) consistent with the
  existing API and tests.
- Represent prices as integers, interpreted as euros; do not introduce a
  floating-point currency representation without changing the domain contract.
- Use `Ostos` for quantity and line-total behavior rather than duplicating that
  logic in `Ostoskori`.
- Preserve the current quantity invariant: `Ostos.muuta_lukumaaraa` may reduce
  quantity to zero but never below zero.
- Tests use `unittest.TestCase` assertions but are run by pytest.
- Do not change `src/ostos.py` or `src/tuote.py`.
- Do not edit tests unless explicitly asked.
- Implement the absolute minimum code needed to make the tests pass.
