# 11)- binary search --->

##---> Liner search
#- Best Case : o(1)
#- Worst Case : o(7)

## --> Binary Search 
#- o (log n)

def binarySearch(aarray,seearch,lowIndex,highIndex) :
    while lowIndex <= highIndex:
        mid = lowIndex + (highIndex - lowIndex) // 2 # floor()
        if aarray[mid] == seearch:
            return mid
        elif aarray[mid] < seearch:
            lowIndex = mid + 1
        else:
            highIndex= mid -1
    return -1
####### --> Sorted Array
r = [10,20,30,40,50,60]  # Length = 7
ssearch = 40
resultt = binarySearch(r,ssearch,0,len(r) - 1 )

if resultt == -1:
    print('Not Found')
else:
    print('found')