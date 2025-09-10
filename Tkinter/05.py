from tkinter import *

root =Tk()
root.geometry("500x500")

mylabel = Label(root , text="my label").pack()

mybutton = Button(root , text='click me').pack()

myinput = Entry(root , width=20).pack()

mytext = Text(root , width=20 , height=5).pack()

mygroup = StringVar()
myoption1 = Radiobutton(root , text='check me 1',variable=mygroup , value='check1').pack()
myoption2 = Radiobutton(root , text='check me 2',variable=mygroup , value='check2').pack()

mychcekbutton = Checkbutton(root , text='chcek me').pack()

myoptions = Listbox(root)
myoptions.pack()
myoptions.insert(1, 'option 1')
myoptions.insert(2, 'option 2')
myoptions.insert(3, 'option 3')
myoptions.insert(4, 'option 4')



root.mainloop()