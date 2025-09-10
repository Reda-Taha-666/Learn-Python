# --> step 1: Setup
books = []
wishlist = []
# --> step 2: Adding Individual Books
add_book = input('Enter the name of a book you own : ')
books.append(add_book)
add_book_2 = input("Enter the name of another book you own (or press 'Enter' o skip):")

if add_book_2:
    books.append(add_book_2)
print(f'Your Library : {books}')

print('\n')
# --> step 3: Managig the wishlist
future_book = input('Enter the name of a book you wish to have in the future : ')
wishlist.append(future_book)
future_book_2 = input("Enter the name of another book you wish to have in the future (or press 'Enter' to skip): ")
if future_book_2:
    wishlist.append(future_book_2)
print('\n')
# --> step 4: Merging Wishlist into Library
your_wishlist = input("Enter the name of a book from your wishlist that you have acquired (or press 'Enter' to skip): ")
if your_wishlist in wishlist:
    books.append(your_wishlist)
    wishlist.remove(your_wishlist)
print(f"Update Library : {books}")
print(f"Update Wishlist : {wishlist}")
print('\n')

# --> step 5: Donating books
donate = input("Enter the name of a book from your Libeary youwish to donate (or press 'Enter' to skip): ")
if donate:
    books.remove(donate)

print(f"Final Library after Donations : {books}")