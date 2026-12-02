import tkinter as tk
import random

def set_color(color):
    root.configure(bg=color)

root = tk.Tk()
root.title("Светофор")
root.geometry("460x300")
root.configure(bg="#ffffff")

button_r = tk.Button(root, text="Красный", command=lambda: set_color('red'))
button_r.place(x=180, y=80)

button_y = tk.Button(root, text='Желтый', command=lambda: set_color('yellow'))
button_y.place(x=180, y=120)

button_g = tk.Button(root, text='Зеленый', command=lambda: set_color('green'))
button_g.place(x=180, y=160)

root.mainloop()
