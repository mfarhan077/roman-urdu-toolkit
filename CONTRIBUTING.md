# Contributing to Roman Urdu Toolkit

Thank you for helping this library understand how people actually type.
Local spelling knowledge is the most valuable contribution here: if your
city or region writes a word differently, that variant belongs in the
normalizer.

## Setup

```bash
git clone https://github.com/mfarhan077/roman-urdu-toolkit.git
cd roman-urdu-toolkit
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Running tests

```bash
pytest
```

All tests must pass before a pull request is merged. CI runs the same
suite on every push and pull request.

## Guidelines

- **Keep it dependency-free.** The library uses only the Python standard
  library; please do not add runtime dependencies.
- **Add tests for every change.** A new spelling variant, intent phrase,
  or date/time expression needs at least one test with a realistic
  example message.
- **One issue per pull request.** Comment on the issue first so two
  people do not solve the same thing twice.
- **Write documentation and code comments in professional English.**
  Roman Urdu appears only as example input strings.
- **Small, focused diffs** are easier to review and merge quickly.

## Good places to start

Issues labelled
[`good first issue`](https://github.com/mfarhan077/roman-urdu-toolkit/labels/good%20first%20issue)
are scoped for first-time contributors. If you have a new idea, open an
issue describing the real message your change would handle.
