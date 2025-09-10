# 6)-Bubble _Sort  --->

gradd = [10,15,30,2,5,1,20,40] # =>[1,2,5,10,15,20,30,40,50,90,100]
print(gradd)
#--> bubble sort algorthm 
# 1) Length for array 
length = len(gradd)
# 2) Loop on elements in array 
for index in range(0,length-1):
    for compare in range (0, length - index -1):
        first = gradd[compare]
        second = gradd[compare +1]
        if first > second:
            gradd[compare] = second
            gradd[compare + 1] = first

print(gradd)
print('Highest Grade : ' + str(gradd[-1]))
print('Loweset Grade : ' + str(gradd[0]))
