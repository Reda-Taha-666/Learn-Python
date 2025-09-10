#----< Projects >----------------------------------
# ---< 1- Password >-------------------------------
Password = input("Please enter your Password : ")
if Password == 'abc':
    print("welcome to the app")
else :
    print("sorry , you can't use the app")
#----< 2- prints >--------------------------------
print("\n")
typed = input("Please type (Yes) , (NO) , (Maype)'\n")
if typed == 'yes':
    print(f"You typed : {typed}")
elif typed == 'no':
    print(f"You typed : {typed} ")
elif typed =='maybe':
    print(f"You typed : {typed} ")
else:
    print(f'You typed {typed} , which in not an option \nPlease stick to the options')

