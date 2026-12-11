# Launcher

A simple desktop game launcher written in Python with tkinter and ttkbootstrap. Add your games once, then start them from a single list.

## Features

- Add a game by choosing its executable and giving it a name
- Launch the selected game (the game starts in its own folder, so it can find its assets)
- Remove games from the list
- Your list is saved automatically and loaded on startup
- Dark theme via ttkbootstrap

## Requirements

- Python 3.10 or newer
- tkinter (bundled with most Python installs; on Arch it comes with the `tk` package)
- [ttkbootstrap](https://ttkbootstrap.readthedocs.io/)

## Setup

Create a virtual environment and install the dependency:

```bash
python -m venv .venv
source .venv/bin/activate        # fish: source .venv/bin/activate.fish
pip install ttkbootstrap
```

## Usage

```bash
python main.py
```

Or, without activating the environment:

```bash
.venv/bin/python main.py
```

- **Add**: enter a name, then pick the file to run. Names must be unique.
- **Launch**: select a game in the list and click Launch.
- **Remove**: select a game and click Remove. There is no confirmation prompt.

## Configuration

Games are stored in `launcher_config.json`, next to `main.py`. It's a plain JSON object mapping each game's name to the path of its executable:

```json
{
    "My Game": "/path/to/my-game"
}
```

You can edit this file by hand, or delete it to start with an empty list. Since it contains paths specific to your machine, consider adding it to `.gitignore`.

## Notes

- Each game must be something the OS can run directly: an executable file, or a script with a shebang line and execute permission. If a game has been moved, renamed or isn't executable, the launcher shows an error message.
- Games that must be started through another program (Steam, Flatpak, Wine) aren't supported, since the launcher runs the file you point it at directly.
- The theme can be changed by editing the `themename` value in `main.py` (for example `flatly`, `superhero` or `cyborg`).