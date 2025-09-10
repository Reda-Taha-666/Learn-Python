items = []
prices =[]
print('\n*** Welcome to the iShop calculator ***\n')
number_of_items = int(input("How many items are there in you basket today? : "))

if number_of_items > 0:
    print("\nLet's get to counting them ... \n")
    for i in range(1,number_of_items+1):
        name = input(f"Please tell me the name of the item number {i} : ")
        items.append(name)
        price = float(input(f"What is the price of {name} $ : "))
        prices.append(price)

    choice = input("\nWold you like to see your entire basket items? ( yes or no ):  ").lower()
    if choice == 'yes':
        print('\n',items,'\n')
        see_price = input("Wold you like to see how huch it'll cost ? ( yes or no ): ")
        if see_price == 'yes':
            print(f"\nBuying these items will cost: {sum(prices)} \n")
        else:
            input("Press Enter to exit .. : ")
    else:
        input("Press Enter to exit .. : ")
else:
    print('Seems like you are not in the mood for shopping today')