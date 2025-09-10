# --> while loop ---> تعني طالما يعني هناك شرط
# ---> while her_name :
#  while confition:
#     do this
#---------------------------------------------------------------|
#--------------------|   مسال العجين   |------------------------|
#         foor loop  |         VS     |       while loop       |
#------------------------------------------------------------- |
# number_of_firends = 10        | while dough > 0:             |
# for x in number_of_firends:   |    barke_cookie()            |
#     brke_cookie()             |    dough -=1                 |
#--------------------------------------------------------------|
correct_password = 'a1b2c3'
entered_password = input("Enter the Password : ")
while entered_password != correct_password:
    print("Incorrect password. try again.")
    entered_password = input("Enter the Password again : ")
print("Access Granted.!.")
