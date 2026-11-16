# Copilot instructions

## Scope and setup

This repository instructions file applies only to `viikko3/login`. Ignore
other weekly exercises and copied project trees when working on this
application.

Run commands from `viikko3/login`. The project requires Python 3.14 or newer
and uses `uv` with the checked-in `uv.lock`:

```powershell
cd viikko3/login
uv sync
```

## Architecture

The application is a small Flask web app:

- `src/index.py` is the development entry point and imports the Flask app.
- `src/app.py` defines routes, renders templates, handles form submissions,
  redirects, and flashes validation/authentication errors.
- `src/services/user_service.py` contains registration validation and
  credential checking. `UserService` accepts a repository dependency so unit
  logic can use a test double.
- `src/repositories/user_repository.py` implements the process-local,
  in-memory user store and exposes the module-level `user_repository`.
- `src/entities/user.py` contains the user entity.
- `src/templates/` contains the Jinja templates for the home, login,
  registration, welcome, and application pages.
- `src/AppLibrary.py` provides Robot Framework keywords that reset the app and
  create users through HTTP.
- `src/tests/` contains Robot Framework Browser suites and shared keywords in
  `resource.robot`.

The application is intentionally stateful only within the running process:
users are not persisted to a database. The `POST /tests/reset` route clears
the repository and is used by browser-test setup.

## Running and testing

Start the Flask server on the port expected by the tests:

```powershell
cd viikko3/login
uv run python src/index.py
```

Keep the server running in one terminal. In a second terminal, from the same
project directory, run the Robot suites:

```powershell
uv run robot src/tests
uv run robot src/tests/home.robot
uv run robot src/tests/login.robot
uv run robot src/tests/register.robot
```

Run one Robot test by its exact test-case name:

```powershell
uv run robot --test "Login With Correct Credentials" src/tests/login.robot
```

The browser tests use `robotframework-browser` with Chromium. Shared browser
configuration is in `src/tests/resource.robot`; it defaults to a visible
browser with a 500 ms delay. The suite can be switched to headless mode by
overriding its `${HEADLESS}` variable when invoking Robot.

There is no configured build step, repository-wide test command, or linter for
this project. Test dependencies are declared in `pyproject.toml`.

## Conventions

- Preserve the existing direct-import layout from the `src` working context,
  such as `from services.user_service import user_service`.
- Keep validation and authentication rules in `UserService`; keep collection
  and lookup behavior in `UserRepository`; keep HTTP concerns in Flask routes.
- Prefer injecting a repository into `UserService` rather than coupling logic
  tests to the module-level global repository.
- Browser test setup should reset state through `POST /tests/reset` before
  creating fixtures. Do not rely on users created by a previous test.
- Shared browser actions belong in `src/tests/resource.robot` or
  `AppLibrary.py`; individual suites should describe scenarios rather than
  duplicate setup implementation.
- The browser tests assert exact route behavior, page titles, form element
  ids, and flash-message text. Update the matching Robot expectations when
  intentionally changing any of those user-facing contracts.
- The login server listens on `localhost:5001`; keep that port synchronized
  between `src/index.py`, `src/AppLibrary.py`, and `src/tests/resource.robot`.
- `output.xml`, `log.html`, and `report.html` are generated Robot test
  artifacts and should not be treated as application source.
