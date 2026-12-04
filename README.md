# Solar System Simulation

A one-week university Computer Graphics project with planned 2D (Pygame) and 3D (Ursina) solar system views.

## Current status

This repository contains a small Python scaffold and module contracts. The simulations are placeholders; no orbital graphics are implemented yet.

## Setup

Requires Python 3.10 or newer.

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

The starter menu prints which mode was selected. Replace each placeholder in `2D/scene.py`, `3D/scene.py`, and `UI/menu.py` as tasks are completed.

## Project structure

```text
main.py
2D/                 Pygame simulation entry point
3D/                 Ursina simulation entry point
UI/                 Main menu and navigation contract
Data/planets.json   Shared planet facts
Assets/             Textures and other project assets
Documentation/      Team workflow and project board setup
.github/
  PULL_REQUEST_TEMPLATE.md
  ISSUE_TEMPLATE/
```

The 2D and 3D modes run independently. Do not run both frameworks' event loops at the same time: the menu calls one mode, and control returns when that mode exits.

## Team and workflow

See [CONTRIBUTING.md](CONTRIBUTING.md) and [Documentation/TEAM_AND_WORKFLOW.md](Documentation/TEAM_AND_WORKFLOW.md). Put shared tasks in GitHub Issues and use the six-column board described in [Documentation/PROJECT_BOARD.md](Documentation/PROJECT_BOARD.md). Open pull requests into `develop`; keep `main` stable.

## Project requirements

Pygame and Ursina are listed in [requirements.txt](requirements.txt). See [Data/planets.json](Data/planets.json) for the initial planet data format.
