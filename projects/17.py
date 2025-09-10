# --> floot in rondom --> random()
import random
random_number = random.random() * 5 
print(random_number)
#--------------------------------------
print('\n')
#---------------------------------------
# مشروع رمي العمله بطريقتين
#-->  1 ) randint()
import random
print('Welcome to the virtual coin toss game ')
input('Press Enter to Start..')
random_coin = random.randint(0,1)
if random_coin == 0 :
    print('Heads')
else:
    print('Tails')
#--------------------------------------
print('\n')
#-------------------------------------
#-->  2 ) random()
import random
print('Welcome to the virtual coin toss game ')
input('Press Enter to Start..')
random_coin2 = random.random()
if random_coin2 >= 0.5 :
    print('Heads')
else:
    print('Tails')