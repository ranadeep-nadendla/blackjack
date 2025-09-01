# main.py
from blackjack.uigame import BlackjackGame
try:
    import tkinter as tk
except ImportError:  # python 2
    import Tkinter as tk

if __name__ == "__main__":
    root = tk.Tk()
    game = BlackjackGame(root)
    root.mainloop()
