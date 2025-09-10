from tkinter import *
from tkinter import ttk
from tkinter import messagebox


def hello():
    messagebox.showinfo(title='Hello',message='Hello '+myinput.get())

root = Tk()
root.geometry("500x500")

mybutton = ttk.Button(root, text='button',command=hello).pack()
myinput = ttk.Entry(root)
myinput.pack()

root.mainloop()