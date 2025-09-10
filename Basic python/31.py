#  لعبه حجر ورقه مقص 
import random
rock_ascil = "rock 🥌"
scissors_ascil = "scissors ✂"
paper_ascil = "paper 📜"

print('Welcom to the Rock, Paper, Scissors game : ')
confirm = input("Press Enter to continue or type (Help) for the rules help : ").lower()
if confirm =='help':
    print("""
            ************* RULES ******************
            1) You choose and the computer chooses
            2) Rock smashes Scissors -> Rock Wins
            3) Scissorc cut Paper -> Scissors Win
            4) Paper covers Rock  -> Paper wins
          """)
user_choice = input("Enter your choice ( (1) rock 🥌, (2) paper 📜 , (3) scissors ✂ )-> : ").lower()

if user_choice not in ['rock', 'paper', 'scissors']:
    print('Invalid choice .please run the program again and choose rock , paper or scissors . ')

else:
    # Display user choice in ASCII 
    if user_choice == 'rock':
        print('\nYou chose : ',rock_ascil)
    elif user_choice == 'paper':
        print('\nYou chose : ',paper_ascil)
    else:
        print('\nYou chose : ',scissors_ascil)

    #  Computer chosice
    computer_choice = random.choice(['rock', 'paper', 'scissors'])
    if computer_choice == 'rock':
        print('\nComputer chose : ',rock_ascil, '\n')
    elif computer_choice == 'paper':
        print('\nComputer chose : ',paper_ascil, '\n')
    else:
        print('\nComputer chose : ',scissors_ascil, '\n')
# Datermine the winner 
    if user_choice == computer_choice:
        print('It is a tie.!.')
    elif ((user_choice == 'rock' and computer_choice == 'scissors')
        or (user_choice == 'paper' and computer_choice == 'rock')
        or (user_choice == 'scissors' and computer_choice == 'paper')):
        print('You win.!.' ,user_choice, 'beats', computer_choice)
    else:
        print('You lose.!.' ,computer_choice, 'beats', user_choice)
            