#---[ Lower( تجعل جميع الحروف صغيرة ) ,
#--- Upper( تجعل جميع الحروف كبيرة ) ,
#--- capitalize(تجعل الحرف الاول من الكلمه كبير) ]
area = input("Chosse an area : (Cairo) , (Alexandria) , (Tanta) : ")

if area.lower() == 'Cairo':
    print("You chosse : Cairo")

elif area.lower() == 'Alexandria':
    print("You chosse : Alexandria ")

elif area.lower() =='Tanta':
    print("You chosse : Tanta ")

else:
    print(f'You chosse {area} , which in not an option \nPlease stick to the options')
#-------------------------------------------------------------------------------
#---[ Lower( تجعل جميع الحروف صغيرة ) , Upper( تجعل جميع الحروف كبيرة ) ]
""""
نستخدم or او and هما الاتنين صح 
"""
areaa = input("Chosse an area : (Cairo) , (Alexandria) , (Tanta) : ")

if areaa.lower() == 'Cairo' or areaa.lower() == 'Alexandria' or areaa.lower() =='Tanta':
   print(f'{area} is on  our list')
else:
    print(f'sorry, {area} is not on our list')
#-------------------------------------------------------------------------------