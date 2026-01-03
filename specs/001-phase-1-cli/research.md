# Research: Phase 1 CLI Implementation

**Feature**: Phase 1 CLI
**Date**: 2026-01-03

## Decisions & Rationale

### 1. Python Version
- **Decision**: Python 3.10+
- **Rationale**: Provides modern type hinting features (Union types `|`, better error messages) which are beneficial for defining clear domain models and service interfaces without external dependencies like `pydantic`.
- **Alternatives Considered**: Python 3.8/3.9 (older type hinting syntax), Python 3.12 (too new, might have fewer environment guarantees, though unlikely an issue for standard lib).

### 2. Testing Framework
- **Decision**: `pytest`
- **Rationale**: Industry standard for Python. Clean syntax, powerful fixtures for setting up in-memory state for tests.
- **Alternatives Considered**: `unittest` (built-in but verbose).

### 3. CLI Library
- **Decision**: Python Standard Library (`argparse` or `input()` loop)
- **Rationale**: The requirements emphasize "Console Interface" with a menu loop ("Choose actions from a menu"). A simple `while` loop with `input()` is the most robust and dependency-free way to implement an interactive menu-driven CLI as requested. `argparse` is better for single-command execution, but the requirement is an interactive session.
- **Alternatives Considered**: `click` or `typer` (External dependencies, violate "No external libraries" preference for Phase 1 if strictly interpreted, and add unnecessary complexity for a simple menu loop).

### 4. Application Layer Interface
- **Decision**: Explicit Service Class (`TaskManager`)
- **Rationale**: Strictly enforces the separation between CLI and Data. CLI instantiates `TaskManager` and calls methods.
