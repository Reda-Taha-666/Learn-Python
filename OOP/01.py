#  class and object
class Car :
    'بقيه الكلاس هنا '
    pass
#--------------------------------------------------------

# -->  methods and attributes   > الوظائف والخصائص 

class Book:
    title = ''
    author = ''
    pages = 0

my_book = Book()
my_book.title = 'Origin'
my_book.author = 'Dan Brown'
my_book.pages = 350

print(my_book.title)
print(my_book.author)
print(my_book.pages)

second_book = Book()

second_book.title = 'Into the water'
second_book.author = 'Paula Hawkins'
second_book.pages = 567