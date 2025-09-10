#  حل مشروع المحفظه بطريقتين 
# step 2
""""
---> choice()  طريقه اختيار عنصر من قائمه
---------------------------------------------
--->   اهم اربع حاجات بنمشي عليها في كتابه الكود 
                                 يكون سهل القراءة
 --> (الصيانه)  ,  --> (التعاون)
 --> (اصلاح الاخطاء),--> (الاداء)
"""
import random
print("Welcome to whose nwallet? \nYou will give me a list of names, and I will pick a person to pay")
names = input("If you're ready , enter the names separated by a comma : ").split(", ")
print(f"Please ask:' {random.choice(names)} ' to take his wallet out. Dinner is on him ")
""""
----> function
        print()
        len()
        type()
        int()
        .....>
----->  method -- > امر له علاقه بامر تاني فرع منه
            fruits = []
            fruits.append()
            fruits.remove()
            fruits.extend()
            fruits.choice()
            fruits.randint()
"""