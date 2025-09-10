# 2--> extend()

class_a = ['Tom' , 'Jack' , 'sarah' , 'ben']
class_b = ['Fred' , 'Tine' , 'Michael' , 'Jon']
#----------------------------------------------
#class_a.extend(class_b)
#print(class_a)
#  -->    and    |----------->
all_students = []
all_students.extend(class_a)
all_students.extend(class_b)
print(all_students)
# -->     and  |------------->
students = class_a + class_b
print(students)
#------------------------------------------------------------

# 3--> remove()
numbers = [3,4,6,7,8,9,10,2]
numbers.remove(3)
print(numbers)