from tkinter import *
import webbrowser

def myfunction():
    link = mytext.get()
    webbrowser.open(link)

windo = Tk()
windo.title("Web Browser")
windo.geometry("500x300")

mylabel = Label(windo , text='Web Browser' , font='Tahoma 30 bold')
mylabel.pack(pady=10)

mytext = Entry(windo , width=50)
mytext.pack(pady=20)

mybutton = Button(windo , text='Go to Link',fg='red' , bg='black' , font='Helvatica 10 bold', command=myfunction)
mybutton.pack()


windo.mainloop()