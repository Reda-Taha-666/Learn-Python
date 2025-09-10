# 3) A --> Type Conversion( str() , int() )            تحويل نوع البيانات
#    B -->  Math OPeration( + , - , * , / )            العمليات الحسابيه 
#      --> F-string
#      --> projects( 1 , 2 , 3 )
#-------------------------------------------------------------------------------
"""                                                       
index :--> فهرس
input :--> مدخل 
Round brackets ()
curly bracket {}

"""
#--------------------------------------------------------------------------------
# ---> A 
print('Good Morning' [0:4])
print(len(str(1234567890123)))   #--> int() ==> str()
#-------------------------------------------------------------------------------
#   Exam 1
number = input("Enter your OIN Number :")
print(len(str(number)))
#-------------------------------------------------------------------------------
# type( integer = int() , string = str() , float = float() , boolean = bool() )

print( type(2) )
print( type('2') )
print( type(2.5) )
print( type(True) )

#-------------------------------------------------------------------------------
# --> B
# ------>   Exam 2

numbers = input("please enter to digits : ")
first_number = int(numbers[0])
second_number = int(numbers[1])
print(first_number + second_number)
#------------------------------------------------------------------------------
