" LINEAR SEACRH "

def linear_search(self,target):
    for index,i in enumerate(arr):          # "enumerate" gives the index as well 
        if i == target:
            return index
    return -1

arr = [-1,2,5,11,22,55]
ls = linear_search(arr ,22)
print(ls)