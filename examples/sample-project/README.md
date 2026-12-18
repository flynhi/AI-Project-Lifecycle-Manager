# Sample Task Tracker

A deliberately small Python project used to evaluate Project Lifecycle Manager workflows.

## Purpose

This sample provides a simple task tracker with an intentionally incomplete project record. It is a fixture for manual agent testing, not a production application.

## Setup

Requires Python 3.10 or newer.

```bash
python -m unittest discover -s tests -v
```

## Current known state

- The task model and in-memory store are implemented.
- Unit tests cover adding and listing tasks.
- Persistence, deletion, and a command-line interface are not implemented.
- No dependency installation is required.
