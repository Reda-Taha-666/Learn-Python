#  عمل قائمه من النصوص 
names_string = input("Enter names separated by a comma .. : ")
name = names_string.split(", ")   # -->  split() لعمل فصل لكل العناصر التي يضيفها المستخدم بعد الكوما او التحديد
print(type(name))
print(name)
#------------------------------------------------------------------------------
names = ['jon', 'tom', 'jack']
print(len(names))