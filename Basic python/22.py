#  مشروع التحقق من ان المستخدم ادخل قميمه ام لا 
name = input('What is your name : ')
if name:
    print(f'Hell, {name}')
else:
    print('You forgot to enter your name.!')
#--------------------------------------------------------------------
#   مشروع التحقق من ان القيمه التي اخذها موجوده في القائمه ام لا
fruit_basket = ['Apples' , 'Oranges' , 'Bananas']
guess = input('Guess the name of the fruits in the basket : ')
if guess in fruit_basket :
    print('Good Guess')
else:
    print('Sorry, better luck next time ')
#---------------------------------------------------------------------