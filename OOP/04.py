
#  ' كلاس اسمو بروفيل هيخزن بيانات المستخدمين علي التطبيق 
#    بتاعك ويكون فيه اسم المستخدم وايميله واللغه الا بيتعلم بيها  '

class Profile:
    def __init__(self, name, age , email, language) :
        self.name = name
        self.age = age
        self.email = email
        self.langutch =language

porson1 = Profile('Reda',18 , 'reda@gamial.com', 'Arabc')
porson1 = Profile('Tim',23 , 'tim@gamial.com', 'English')
porson1 = Profile('Jon',15 , 'jon@gamial.com', 'fransh')