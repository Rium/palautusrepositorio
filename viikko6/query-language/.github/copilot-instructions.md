# Copilot instructions

## Build, test, and lint

- The project requires Python 3.14 or newer, as specified in `pyproject.toml`.
- Run the application from the `query-language` directory with `python src\index.py`. It downloads NHL data from a remote URL, so this command requires network access.
- Check source syntax with `python -m compileall src`.
- Run all unit tests with `python -m unittest discover -s tests`.
- Run one test with `python -m unittest discover -s tests -p test_query_parser.py -k test_parses_the_example_query`.
- No build backend or linter is configured.

## Architecture

- `player_reader.py` downloads semicolon-separated player data and creates `Player` instances.
- `player.py` defines the player data model; `points` is computed from goals and assists.
- `statistics.py` loads players through `PlayerReader` and provides search, team, ranking, and matcher-based filtering. `matches()` delegates each player check to `matcher.test(player)`.
- `matchers.py` defines predicates and their combinators. `And`, `Or`, and `Not` compose matcher objects; leaf matchers evaluate player attributes.
- `index.py` wires the reader and statistics together, and uses `QueryBuilder` to construct a matcher tree before passing it to `Statistics.matches()`.
- `parse(query)` in `index.py` converts the textual query language into matchers through `QueryBuilder`, then returns a matcher for `Statistics.matches()`.

## Project conventions

- Matchers expose `test(player)` and return a boolean. Attribute matchers use player attribute names such as `goals`, `assists`, and the computed `points`.
- `QueryBuilder` is immutable: each chained method returns a new builder containing the added matcher. `build()` returns `All` for an empty query and otherwise combines its matchers with `And`.
- `one_of()` accepts matcher objects or nested `QueryBuilder` instances. It builds nested builders and combines the alternatives with `Or`.
- The query parser accepts `team = XXX`, numeric `>=` and `<` comparisons, and lowercase `not`, `and`, and `or`; precedence is `not`, then `and`, then `or`. Invalid queries raise `ValueError`.
- Source files use direct imports from the flat `src` directory. Run the application using the entry point above so these imports resolve as intended.
