# method ( magic method ,  )
# --> magic method [ __init__ , ]
# --->  __init__ = initialize ->          'تعني البدء او التهيئه '
#
#----------------------------------------

class Book:
    def __init__(self, title, author, pages) :
        self.title = title
        self.author = author
        self.pages = pages

new_book = Book('origin', 'Don Brown', 450)
third_book = Book('Days of our lives', 'samuel Mandy',250)
fourth_book = Book('Still Alice', 'Lisa Genova',188)

print(f"The book's title is : {third_book.title}")
print(f"The book's author is : {third_book.author}")