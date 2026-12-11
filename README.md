# Launcher

A simple game launcher built with tkinter and ttkbootstrap. Add your games once, launch them from one list.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install ttkbootstrap
```

## Run

```bash
python main.py
```

- **Add**: pick a game's executable and give it a unique name
- **Launch**: start the selected game
- **Remove**: delete the selected game

Games are saved in `launcher_config.json` next to `main.py`.
