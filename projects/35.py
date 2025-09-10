travel_list = input("Please type the names of the countries separated by a comman : ").split(', ')
for country in travel_list:
    print(country,'\n')
    visited = input(f'Have you ever visited {country} before ? ( yes or no ): ' ).lower()
    if visited == 'yes':
        print('I hope you had a wonderful time \n')
    else:
        print('I hope you get to visit it soon \n')
    print('----------------------------------------------------')
input('Press enter to exit')