from tkinter import *
from tkinter import ttk

root = Tk()
root.geometry("500x500")

mybutton = Button(root, text='button').pack()
mybutton2 = ttk.Button(root, text='Button 2').pack( padx=10, pady=10)


mylabel = Label(root , text="my label").pack()
mylabel2 = ttk.Label(root , text="my label").pack( padx=10, pady=10)

myinput = Entry(root , width=20).pack()
myinput2 = ttk.Entry(root , width=20).pack( padx=10, pady=10)


myoption1 = Radiobutton(root , text='check me 1',variable='mygroup' , value='check1').pack()
myoption2 = ttk.Radiobutton(root , text='check me 1',variable='mygroup' , value='check2').pack( padx=10, pady=10)

myoption3 = Radiobutton(root , text='check me 2',variable='mygroup' , value='check3').pack()
myoption4 = ttk.Radiobutton(root , text='check me 2',variable='mygroup' , value='check4').pack( padx=10, pady=10)

mychcekbutton = Checkbutton(root , text='chcek me').pack()
mychcekbutton2 = ttk.Checkbutton(root , text='chcek me').pack()

mylist = ttk.Combobox(root, values=['python','AI','R','Mahine Learning']).pack()

root.mainloop()