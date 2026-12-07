#From August Martin 12/6/2026
from tkinter import simpledialog, messagebox

name = simpledialog.askstring("Hello", "What is your name?")
age = simpledialog.askinteger("Hello", "How old are you?")

messagebox.showinfo("Hello", "Hello " + name + "\nToday is going to be a great day!\nIn 2 years, you will be " + str(age + 2) + " years old")
