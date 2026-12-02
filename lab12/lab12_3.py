import tkinter as tk
import random

def check_guess():
    try:
        guess = int(entry.get())
    except ValueError:
        label.config(text="Введите число!")
        return

    if guess == secret:
        label.config(text="Ты угадал!")
    elif guess < secret:
        label.config(text="Больше!")
    else:
        label.config(text="Меньше!")
    

root = tk.Tk()
root.title("Угадай число")
root.geometry("460x300")
root.configure(bg="#ffffff")
secret = random.randint(1, 100)

entry = tk.Entry(root)
entry.place(x=165, y=40)

button = tk.Button(root, text="Угадать", command=check_guess)
button.place(x=180, y=80)

label = tk.Label(root, text='')
label.place(x=180, y=150)

root.mainloop()
