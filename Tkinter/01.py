#Graphical User InterFace (GUI)

from tkinter import *

myframe = Tk()
myframe.title("My App")
myframe.geometry("500x300")

#  Button 
mybutton = Button(myframe , text='Click me' , fg='red' , bg='black' , font='Helvatica 20 bold',  command=exit)
mybutton.pack()



myframe.mainloop()