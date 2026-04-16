# Complete CarbonIQ Dashboard Application

import tkinter as tk
import random
import time

class CarbonIQ:
    def __init__(self, master):
        self.master = master
        master.title("CarbonIQ Dashboard")

        # Adding a canvas for the background animation
        self.canvas = tk.Canvas(master, width=800, height=600)
        self.canvas.pack()

        self.create_background()
        self.create_widgets()

    def create_background(self):
        # Creating animated floating carbon atoms
        self.atoms = []
        for i in range(30):
            x = random.randint(0, 800)
            color = self.get_color()
            self.atoms.append(self.canvas.create_oval(x, 600, x + 10, 610, fill=color, outline=''))

        self.animate_atoms()

    def animate_atoms(self):
        for i in range(len(self.atoms)):
            x, y = self.canvas.coords(self.atoms[i])[:2]
            new_y = y - random.randint(1, 3)  # different speeds
            if new_y < 0:
                new_y = 600
                self.canvas.coords(self.atoms[i], random.randint(0, 800), new_y)
            else:
                self.canvas.move(self.atoms[i], 0, -random.randint(1, 3))
        self.master.after(50, self.animate_atoms)

    def get_color(self):
        emission_level = random.randint(1, 3)  # 1:low, 2:medium, 3:high
        if emission_level == 1:
            return 'green'
        elif emission_level == 2:
            return 'blue'
        else:
            return 'pink'

    def create_widgets(self):
        self.label = tk.Label(self.master, text="Welcome to CarbonIQ!")
        self.label.pack()

        self.quit_button = tk.Button(self.master, text="Quit", command=self.master.quit)
        self.quit_button.pack()

def main():
    root = tk.Tk()
    app = CarbonIQ(root)
    root.mainloop()

if __name__ == '__main__':
    main()