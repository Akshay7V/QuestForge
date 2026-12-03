
# QuestForge

A modular, turn-based RPG battle engine built incrementally to demonstrate core Object-Oriented Programming (OOP) principles and software design patterns.

## Overview

QuestForge is structured as a progressive, milestone-driven project. Each stage introduces a new architectural concept or design pattern that integrates directly into the existing codebase without discarding previous work. Upon completion, all modules combine into a playable turn-based combat engine showcasing over 15 OOP concepts and design patterns.

## Implementation & Language Support

- **Primary Implementation:** Python
- **Language-Agnostic Design:** Core concepts and milestones are specified using plain-English requirements and pseudocode, allowing the system to be implemented in Python, Java, C#, C++, JavaScript, Go, or any other object-oriented language.

## Getting Started

### Prerequisites
- Python 3.x (or an equivalent runtime for your chosen language)
- Git

### Installation
```bash
git clone https://github.com
cd QuestForge
```

### Usage
```bash
python main.py
```

## Project Roadmap

- [x] **Initialization:** Repository setup and base directory structure
- [ ] **Phase 1:** Core domain models and basic turn loop
- [ ] **Subsequent Phases:** Progressive integration of OOP principles and design patterns



# QuestForge — SOLID Principles

How the five **SOLID** principles are used in this project:

- **S — Single Responsibility:** `domain/` handles only game rules (no `print()`), while `play.py` handles screen output (`print()`).
- **O — Open/Closed:** New characters (`Rogue`) and gear (`Armor`) can be added without changing `battle.py` or `inventory.py`.
- **L — Liskov Substitution:** Any subclass (`Warrior`, `Mage`, `Cleric`, `Rogue`) can safely replace `Character` in a party battle without breaking anything.
- **I — Interface Segregation:** Items are split into `Usable` (potions) and `Equippable` (weapons/armor) so classes only implement methods they actually use.
- **D — Dependency Inversion:** `battle.py` and `inventory.py` depend on abstract blueprints (`Character`, `Usable`), not specific classes (`Warrior`, `HealthPotion`).
