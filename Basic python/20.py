#  1--> append()
colors = []
first_color = input(' Add the first color you like : ')
colors.append(first_color)
typed  = input('Do you want to Add more color? (Yes or No) : ').lower()
if typed == 'yes' :
    color = input('Add another coler to the list : ')
    colors.append(color)
    print(colors)
else:
    print('The coler you like is : ')
    print(colors)
