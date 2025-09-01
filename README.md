Blackjack Game (Tkinter)

A simple Blackjack game implemented in Python with a Tkinter GUI. It includes card image assets and basic gameplay: deal, hit, stand, dealer auto‑play, score display, and win/tie/bust messages.

Features
- Tkinter GUI with player and dealer hands
- Dealer follows standard rules (hits until 17)
- Hidden dealer card until stand
- Card images bundled in `blackjack/cards/`

Requirements
- Python 3.x with Tkinter available
  - macOS: Tkinter is bundled with the official Python installer; with Homebrew you may need `brew install python-tk`.
  - Ubuntu/Debian: `sudo apt-get install python3-tk`.
  - Windows: Tkinter is included with the official Python installer.

Quick Start
1) (Optional) Create and activate a virtual environment
   - macOS/Linux:
     - `python3 -m venv .venv`
     - `source .venv/bin/activate`
   - Windows (PowerShell):
     - `py -m venv .venv`
     - `.\.venv\Scripts\Activate.ps1`

2) Run the game
- `python main.py`

Project Structure
- `main.py`: Tkinter app entry point
- `blackjack/`: Game logic and assets
  - `deck.py`, `hand.py`, `card.py`: Core game classes
  - `uigame.py`: Tkinter UI/game loop wrapper
  - `cards/`: Card image assets and their metadata
- `html/`: A lightweight, experimental web UI mock (no backend wired)
- `pyproject.toml`: Project metadata

Notes
- The `html/` directory contains a front‑end prototype that expects `/start_game`, `/hit`, and `/stand` endpoints. No server is provided in this repo; the HTML is for demo/reference only.
- Card assets have their own notices in `blackjack/cards/` (see `COPYING`, `AUTHORS`, and `README`). Please review those files for licensing details of the images.

Troubleshooting
- If Tkinter import fails, install the Tk bindings for your OS (see Requirements).
- If images do not render, ensure the working directory is the project root so relative paths to `blackjack/cards/*.ppm` resolve correctly.
