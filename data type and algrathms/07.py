# 10)- Linear Search

def linearSearch(array ,query):
    for indd in range(0 , len(array)):
        if array[indd] == query:
            return indd
    return -1


ggr = [3,6,9,4,7,10]
search = 12
result =linearSearch(ggr,search)

if result == -1:
    print('Not Found')
else:
    print('found')