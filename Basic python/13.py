# ---------------------< nested if statements >-------------------------

Egyptian = input('Are you Egyptian --> (Yes or No): ').lower()
if Egyptian == 'yes' :
    age_18 = input('Are you over 18 years old --> (Yes or No): ').lower()
    if age_18 == 'yes' :
        print('You can extract the card')
    else:
        print('sorry, you have to be 18 or older ')
        print('please try again When you are 18 ')
else:
    print('The service is available for Egyptians only.')