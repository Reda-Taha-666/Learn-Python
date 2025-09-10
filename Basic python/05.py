#--------[ Project 2 ]-------------------------


#-------------<1- inputs >----------------------
str_length = input("Please type Length : ")
str_width = input("Please type Width : ")
str_price = input("How much for 1 meter? : ")
#----------<2- Convert type  >------------------
length = float(str_length)
width = float(str_width)
price = float(str_price)
#-----------<3- Math OPeration( * ) >-----------
area = (length * width)
total_price = (area*price)
#----------<4- Type Conversion >---------------
str_area = str(area)
str_total_price = str(total_price)
#-----------<5- print  >------------------------
print("The total area is : " + str_area)
print("Give the guy : $" + str_total_price)
#----------------------------------------------