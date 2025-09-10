# --> Multiline print statement --> print("""   text   """)
#----------------------< Project >--------------------
print("""Welcome to my island.!\n
Ther are two doors in front of you . | an red door and | a blue door """)
color = input('Which door do you want to open? : ').lower()

if color == 'red':
    print('Great.! new entered a room. \n you found ther boxes: 🎁 white , 🎁 black , 🎁 green ')
    box = input('Which box do you open : ').lower()
    if box == 'white' :
         print('Oops! You opend a box filled with snakes 🐍 🐍 🐍')
    elif box =='black':
        print('Oops! You opend a box filled with spiders 🕷 🕷 🕷')
    elif box =='green':
     print('Congratulations.! you found the treasure.! ✨ 🎉 🎊 🏴‍☠️')
    else:
        print('Invalid choice.! 👩‍💻')
elif color == 'blue':
    print('Oops! You chose the crocodile door. \nGame Over! 🐊 🐊')
else:
    print('Invalid choice.! 👩‍💻')