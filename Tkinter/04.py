from tkinter import *

root = Tk()
root.geometry("500x500")

# --> my button
button1 = Button(root, text='Button 1')
button1.grid(row=0 , column=0 , padx=10 ,pady=10)

button2 = Button(root, text='Button 2')
button2.grid(row=0 , column=1 , padx=10 ,pady=10)

button3 = Button(root, text='Button 3')
button3.grid(row=1 , column=0 , padx=10 ,pady=10)

button4 = Button(root, text='Button 4')
button4.grid(row=1 , column=1 , padx=10 ,pady=10)

button5 = Button(root, text='Button 5')
button5.grid(row=2 , column=0 , columnspan=2 , padx=10 ,pady=10)

button6 = Button(root, text='Button 6')
button6.grid(row=0 , column=2 , rowspan=2 , padx=10 ,pady=10)



root.mainloop()

""""
  row = عمود ,
  column = صف ,
|-----------------|----------------|-----------------|
|                 |  columnspan=2  |                 |
|-----------------|-------|--------|-----------------|
|          (1)            |         (2)              |
|   row=0 , column=0      |    row=0 , column=1      |
|                         |                          |-------------|
|-------------------------|--------------------------|  rowspan=2  |
|         (3)             |          (4)             |-------------|
|   row=1 , column=1      |     row=1 , column=1     |
|                         |                          |
|-------------------------|--------------------------|
|                                                    |
|                    sticky='we'                     |
|                                                    |
|----------------------------------------------------|

"""