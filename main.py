import tkinter as tk, os

class Launcher(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Launcher")
        self.geometry("640x480")

        bar = tk.Frame(self)
        bar.pack(fill="x", padx=10, pady=(0, 10))
        tk.Button(self, text='Launch', command=self.launch).pack(side="left")
        tk.Button(self, text='Add', command = self.add).pack(side="left")
        tk.Button(self, text='Remove', command = self.remove).pack(side="left")

    def launch(self):
        pass

    def add(self):
        pass

    def remove(self):
        pass



if __name__ == "__main__":
    Launcher().mainloop()