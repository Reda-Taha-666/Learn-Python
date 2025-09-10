#---------------< If Condition >---------------
#--------------( if , else , elif )------------
""""
> اكبر من 
< اصغر من 
>= اكبر من او يساوي 
<= اضغر من او يساوي 
!= لا يساوي 
"""
#-----------------< Exame 1 >------------------
print("Welcome to my applicaion ")
age = int(input("How old are You : "))
if age >= 12 :
    print("Good , you can use the app")
else :
    print("Sorry , you can't use the app\n")
#----------------------------------------------
#--------------< Exame 2 >---------------------
number = float(input("Enter a number : "))
if number > 0 :
    print(f"Your number is positive : {number}")
elif number < 0 :
    print(f"Your number is negative : {number}")
else :
    print("Your number is Zero")
#-------------------------------------------------