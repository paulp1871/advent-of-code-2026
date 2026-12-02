# Advent of Code 2026

My solutions to the [Advent of Code 2026](https://adventofcode.com/2026) challenge.

## Layout

Each day's solution lives in its own directory:

```
day-1/main.py
day-2/main.py
...
```

## Setup

Requires Python 3.14+ and [uv](https://docs.astral.sh/uv/).

```sh
uv sync
```

Puzzle inputs are fetched straight from the Advent of Code site, which requires your session cookie. Create a `.env` file in the repository root:

```
SESSION_COOKIE=your_session_cookie_here
```

You can find the cookie value in your browser's dev tools (the `session` cookie on adventofcode.com) after logging in. `.env` is gitignored, so it won't be committed.

## Running

```sh
uv run day-1/main.py
```
