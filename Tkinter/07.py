from tkinter import *
from tkinter import ttk
from tkinter import filedialog

def myfile():
    fille = filedialog.askopenfilename(title='open your fille')   #   تسال المستخدم اختار الملف
    
    
    myinput.insert(0, fille)

root = Tk()
root.geometry("500x500")

mybutton = ttk.Button(root, text='button',command=myfile).pack()
myinput = ttk.Entry(root)
myinput.pack()

root.mainloop()