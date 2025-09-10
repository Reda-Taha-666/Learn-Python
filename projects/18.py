#   تحدي انشاء لعبه تخمين وجه العمله 
#  الخطوات 
# print welcom to user 
#
import random

print('Welcome to the Coin Guessing game..! ')
print("chosse a method to toss the coin :\n1. Using random.rondom() \n2. Using random.rondint()")
choice = int(input('Enter choice (1 or 2) : '))
#-------------------------------
if choice == 1 :
    random_number = random.random()
    if random_number >= 0.5 :
        computer_result = 'Heads'
    else:
        computer_result = 'Tails'
elif choice == 2 :
    if random.randint(0,1) == 0 :
        computer_result = 'Heads'
    else:
        computer_result = 'Tails'
else:
    print('Invalid choice. please select either (1 or 2)')
#-------------------------------
user_choice = input('Enter your Guess (Heads or Tails) : ')

if user_choice.lower() == computer_result.lower() :
    print('Congrations.! You Won.!')
else:
    print('Sorry, you lost.!')
print(f"The computer's coin toss result was : {computer_result}")