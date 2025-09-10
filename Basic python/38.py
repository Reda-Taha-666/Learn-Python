# حل تحدي جدول الضرب

print('*** Welcome to the multiplication taple ***')
number = int(input('Enter a number : '))
print(f"Multiplication taple for {number} :\n")
for i in range(1,13):
    resalt = number *  i
    print(f"{number} x {i} = {resalt}")
