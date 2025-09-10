#   تحدي معرفه الرقم زوجي ولا فردي وطباعه الزوجي فقط    --> % قسمه
numbers = [1,2,3,4,5,6,7,8,9,10]
for n in numbers:
    if n % 2 == 0 :
        print(n,'\n')
print('Finished the loop successfully ')
#----------------------------------------------------------------------
attendees = ['Romany', 'Jack', 'Tim', 'Ramy', 'Taha', 'Sameh', 'janna']
for person in attendees:
    print(person)
    attendance = input('Is this person attending.? ( yes or no ): ')
    if attendance == 'yes':
        print('Attendance confirmed.! 🎉🎊🤩', person)
    else:
        print('Attendance not confirmed.! 😒😔😤')
    print('------------------------')