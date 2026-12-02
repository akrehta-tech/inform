import tkinter as tk
import random

def show_msg():
    ch = random.choice(['Ты сегодня сделаешь что-то крутое!', 'Сегодня — хороший день для чая.', 'Твоя следующая оценка — 5!'])
    label.config(text=ch)

root = tk.Tk()
root.title("Информационная панель")
root.geometry("460x300")
root.configure(bg="#ffffff")

button = tk.Button(root, text="Скажи мне что-нибудь", command=show_msg)
button.place(x=150, y=100)

label = tk.Label(root, text='')
label.place(x=130, y=160)

root.mainloop()
