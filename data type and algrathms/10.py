#13)- Hash Table 
 # name =reda
 # age = 18 
 # mone = 200.5 
 # happy = True 
 # Person = ['reda',18.200.5,True]
 #---> Dictionary (Hash Table)
###################################################################
#person = {'name': 'reda' , 'age': 18 ,'mone' : 200.5 , 'happy' : True }
#person1 = {'name': 'taha' , 'age': 19 ,'mone' : 300.5 , 'happy' : False }
#persons = [person,person1]
#print(persons)
###################################################################
persons =[{'name': 'reda' , 'age': 18 ,'mone' : 200.5 , 'happy' : True },
          {'name': 'taha' , 'age': 50 ,'mone' : 800.5 , 'happy' : True },
          {'name': 'mahmoed' , 'age': 80 ,'mone' : 900.5 , 'happy' : True }]
for ins in range(0, len(persons)):
    print(persons[ins]['name'])