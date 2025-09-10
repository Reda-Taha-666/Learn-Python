from customtkinter import *

root = CTk()
root.title("Data Entry Forms")
root.geometry("470x340")
# --> Title
title = CTkLabel(root, text='Data Entry Forms')
title.grid(row=0 , column=0, pady=10)


root.mainloop()