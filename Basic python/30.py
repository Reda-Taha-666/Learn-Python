# capitalize()
guests = ['Ramy', 'Taha', 'Sameh', 'janna']
name = input('Please enter your name : ').capitalize()
if name in guests:
    print('Good to see you,', name , '\nWelcome to the party')
else:
    print('Sorry, could not find the name ', name , 'on our list ..>')