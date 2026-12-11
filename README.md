# QuestForge

A modular, turn-based RPG engine built in Python demonstrating SOLID design principles, Gang of Four (GoF) design patterns, and JSON state persistence.

## Prerequisites

- **Python 3.10+**
- **pytest** (optional, for running the automated test suite)

## Project Layout

```text
QuestForge/
├── domain/           # Core RPG models (Character, classes, items, inventory, battle)
├── patterns/         # Creational, Structural, and Behavioral design patterns
├── infra/            # Save adapters (JSON file & in-memory persistence)
├── tests/            # Automated pytest unit & integration tests
├── play.py           # Main CLI entry point
├── ARCHITECTURE.md   # System component diagram, SOLID notes, and design trade-offs
└── README.md         # Setup and execution guide
```

## How to Run

1. **Clone or open the repository** in your terminal:
   ```bash
   cd QuestForge
   ```

2. **Run the RPG simulation:**
   ```bash
   python play.py
   ```
   Running `play.py` executes the party setup, multi-enemy combat loop, event notifications, and writes the saved game state to `save.json`.

## Running Tests

To run the automated test suite with `pytest`:

```bash
pip install pytest
pytest -v
```

## Architecture & Design

For the full component diagram, SOLID compliance notes, and design pattern trade-offs, see [`ARCHITECTURE.md`](ARCHITECTURE.md).
