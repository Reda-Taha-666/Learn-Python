#   تحدي انشاء نظام السله
basket = []
all_price = []
print('\n*** Welcome to the iShop calculator ***\n')
items = int(input("How many items are there in you basket today? : "))
print("\nLet's get to counting them ... \n")
for i in range(1,items+1):
    name = input(f"Please tell me the name of the item number {i} : ")
    basket.append(name)
    price = float(input(f"What is the price of {name} $ : "))
    all_price.append(price)
see = input("\nWold you like to see your entire basket items? ( yes or no ):  ")
if see == 'yes':
    print('\n',basket,'\n')
how_much = input("Wold you like to see how huch it'll cost ? ( yes or no ): ")

if how_much == 'yes':
    print(f"\nBuying these items will cost: {sum(all_price)} \n")