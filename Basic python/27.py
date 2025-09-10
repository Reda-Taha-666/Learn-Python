# --> Nested list  --> القوائم المتداخلة  
basket = [ ['Apples', 'Bananas'] , ['Milk', 'Water'] ]
print(basket[0][0])
print(basket[0][0],basket[1][0])
#----------------------------------------------------------
basket2 = [ ['Apples', 'Bananas'] , ['Milk', 'Water'] ]
basket2.append(['Cake', 'Candy'])
print(basket2)
print('\n')

#-----------------------------------------------------------
# --> insert()
#--> list.insert (index , element)
books = ['book-2', 'book-3', 'book-4', 'book-5' ]
print(books)
books.insert(0,'book-1')
print(books)
books.insert(6,'book-6')
print(books)