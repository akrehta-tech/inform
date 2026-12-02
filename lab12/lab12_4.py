import tkinter as tk

clicks = 0

def on_click():
    global clicks
    clicks += 1
    if clicks == 7:
        label.config(text="Ты настойчив! Вот тебе сюрприз: ты победил!")

root = tk.Tk()
root.title("Что?")
root.geometry("460x300")
root.configure(bg="#ffffff")

button = tk.Button(root, text="Запустить", command=on_click)
button.place(x=150, y=100)

label = tk.Label(root, text='')
label.place(x=80, y=160)

root.mainloop()
