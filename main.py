import subprocess, json
from pathlib import Path
# pyrefly: ignore[missing-import]
import ttkbootstrap as ttk
import tkinter as tk
from tkinter import filedialog, simpledialog, messagebox

class Launcher(ttk.Window):
    def __init__(self):
        super().__init__(themename="darkly")

        self.title("Launcher")
        self.geometry("640x480")

        self.gameslist = tk.Listbox(self, font=("jetBrains mono", 12), 
        activestyle="none", bg=self.style.colors.bg, 
        fg=self.style.colors.fg, selectbackground=self.style.colors.inputbg,
        selectforeground=self.style.colors.inputfg, highlightthickness=0,
        borderwidth=0, relief="flat"
        )
        self.gameslist.pack(expand=True, fill="both", padx=10, pady=(0, 10))
        self.config_path = Path(__file__).parent / "launcher_config.json"

        try:
            with self.config_path.open("r", encoding="utf-8") as f:
                self.games = json.load(f)
        except FileNotFoundError:
            self.games = {}
        for game in self.games:
            self.gameslist.insert(tk.END, game)
        
        bar = ttk.Frame(self)
        bar.pack(fill="x", padx=10, pady=(0, 10))
        ttk.Button(bar, text='Launch', command=self.launch).pack(side="left")
        ttk.Button(bar, text='Add', command = self.add).pack(side="left")
        ttk.Button(bar, text='Remove', command = self.remove).pack(side="left")

    def launch(self):
        if self.gameslist.curselection() != ():
            cur = self.gameslist.curselection()
            game_name = self.gameslist.get(cur)
            game_path = Path(self.games[game_name])
            try:
                subprocess.Popen(args=[game_path], cwd=game_path.parent)
            except OSError as e:
                messagebox.showerror("Error", f'{e}')


    def add(self):
        game_name = simpledialog.askstring(title="Add Game", prompt="Name for this game")
        if game_name:
            game_path = filedialog.askopenfilename()
            if game_path:
                if game_name not in self.games:
                    self.games[game_name] = game_path
                    self.gameslist.insert(tk.END, game_name)
                    self.save()
                else:
                    messagebox.showerror("Error", "Names cannot be repeated")

    def remove(self):
        if self.gameslist.curselection() != ():
            cur = self.gameslist.curselection()
            game = self.gameslist.get(cur)
            self.gameslist.delete(cur)
            self.games.pop(game)
            self.save()

    def save(self):
        with self.config_path.open("w", encoding="utf-8") as f:
            json.dump(self.games, f, indent=4)

if __name__ == "__main__":
    Launcher().mainloop()