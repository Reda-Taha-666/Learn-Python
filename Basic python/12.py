""""
يكتب عمره معاه رخصه او لا 
لو المستخدم كان اكبر من 18 سنه ومعاه رخصه قياده  نقلو يمكنك القياده 
ولو العكس نقلو لا يمكنك القياده
"""
# --------------< input >------------------
age = int(input("How old are You : "))
licens = input("Do you have a driving license? ( Yes or No ): ")
#--------------------< if >---------------
if age >= 18 and licens.lower() == "yes":
    print('You can drive')
else:
    print("You can't drive")
#-------- -------------------------------------