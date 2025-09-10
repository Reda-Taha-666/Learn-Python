Graphical User InterFace (GUI)  -->  tkinter

stap (1) :

from tkinter import *

name = Tk()

name.mainloop()
----------------------------------------
-->
طريقه تغيير العنوان : 
myframe.title = ('my app)

طريقه تغيير الحجم :
myframe.geometry("500x300")


 Create a Button 

mybutton = Button(myframe , text='Click me')
mybutton.pack()
خصائص :
    fg= 'color'  لون النص ,
    bg= 'color' لون الخلفيه ,
    font='Helvatica 20 bold' تغيير الخط والحجم الخط والسمك ,
    width= 10 الطول ,
    height = 10  العرض ,
    badx= 5 اخذ مساحه من العرض ,
    bady=3 اخذ مساحه من الطول ,
    side= 
    anchoe=''
    ipady=5 مساحه داخليه ,
    ipadx=5 مساحه داخليه ,
    fill=X للسماح للعنصر بالتكبير مع تعبير الصفحه , 
    expand=True للسماح للعنصر بالتكبير مع تعبير الصفحه , 
    expand=Fules للسماح للعنصر بالتكبير مع تعبير الصفحه , 
    fill=Y للسماح للعنصر بالتكبير مع تعبير الصفحه , 
    commend= الاوامر , 


- Widget :
    Button()
    Label()   => text =>print
    Entry()   => input()

طرق العرض   
- pack()
    name.pack()
    name.pack(side= LEFT) --> يسار 
    name.pack(side= BOTTOM) --> اسفل 
- grid()
    name.grid(row=0 , column=0)
    name.grid(row=0 , column=0, columnspan=2)
    name.grid(row=0 , column=0, rowspan=2)

- place()

--------------------------------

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




-------------------------------------------------
filedialog
    filedialog.askdirectory(title='open your filder')    تسال المستخدم اختار المجلد 
    filedialog.askopenfilename(title='open your fille')   تسال المستخدم اختار الملف