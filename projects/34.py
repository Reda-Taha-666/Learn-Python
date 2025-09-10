# مشروع الاشخاص المدعوين 

attendees = input('Enter the names of attendees separated by commas : ').split(', ')
for person in attendees:
    print('\n',person)
    attendance = input('Is this person attending.? ( yes or no ): ')
    if attendance == 'yes':
        print('Attendance confirmed.! 🎉🎊🤩', person)
    else:
        print('Attendance not confirmed.! 😒😔😤')
    print('------------------------')
