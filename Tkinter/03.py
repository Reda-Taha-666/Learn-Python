from tkinter import *

root = Tk()
root.geometry("200x200")

# ---> Button
mybutton = Button(root , text='My button').pack(side=LEFT , anchor='nw' , padx=10, pady=10)

# ---> input
myinput = Entry(root , width=20).pack(side=LEFT , anchor='nw' , padx=10, pady=10)

root.mainloop()