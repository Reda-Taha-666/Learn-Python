from tkinter import *
from tkinter import ttk

root =Tk()
root.title("Data Entry Forms")
root.geometry("470x340")
#--------------------------------------------------------------------
# --> Title
title = Label(root, text='Data Entry Forms' , font='Calibre 20 bold')
title.grid(row=0 , column=0, pady=10 , columnspan=4)
#--------------------------------------------------------------------
# --> First and last name 
fname_label = Label(root, text='First Name :')
fname_label.grid(row=1 , column=0 , padx=10, sticky='w')

fname_entry = ttk.Entry(root, width=20)
fname_entry.grid(row=1 , column=1)
#------------------------------------------------------
lname_label = Label(root, text='   Last Name')
lname_label.grid(row=1 , column=2 , padx=10)

lname_entry = ttk.Entry(root, width=20)
lname_entry.grid(row=1 , column=3 , pady=5)
#----------------------------------------------------
#birth date 
birth_label = Label(root, text='Birth Date')
birth_label.grid(row=2 , column=0 , padx=10 , sticky='w')

birth_entry = ttk.Entry(root, width=20)
birth_entry.grid(row=2 , column=1 , pady=5 , columnspan=3, sticky='we')
#--------------------------------------------------------
#gender
Gender = Label(root, text='Gender')
birth_label.grid(row=3 , column=0 , padx=10, sticky='w')

gender = StringVar()
gender.set('none')

male = ttk.Radiobutton(root, text='Male',variable=gender , value='Male') 
male.grid(row=3 , column=1 , pady=5, sticky='w')

female = ttk.Radiobutton(root, text='Female',variable=gender, value='Female')  
female.grid(row=3 , column=2 , pady=5, sticky='w')
#-----------------------------------------------------------------
# country
country_label = Label(root, text='Country')
country_label.grid(row=4, column=0 ,padx=10,sticky='w')

country_choices = ttk.Combobox(root, width=20, values=['Egypt','saudi Arabia','Syria','UAE','Algeria','Morocco'])
country_choices.grid(row=4,column=1,pady=5,columnspan=3,sticky='w')
#-------------------------------------------------------------
#Addres
text_label = Label(root, text='Address')
text_label.grid(row=5, column=0 ,padx=10,sticky='nw')

text_entry = Text(root,width=20, height=5)
text_entry.grid(row=5, column=1, pady=5,columnspan=3,sticky='we')
#---------------------------------------------------------------------
#buttons
save = ttk.Button(root,text='seve')
save.grid(row=6,column=1,padx=10,sticky='e',ipadx=10)

clear = ttk.Button(root, text='clear')
clear.grid(row=6,column=3,padx=10,sticky='w',ipadx=10)

root.mainloop()