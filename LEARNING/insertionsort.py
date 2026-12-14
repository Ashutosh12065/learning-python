''' Insertion Sort '''

def insertion_sort(arr):
    n = len(arr)
    for i in range(1,n):  # First element is taken as already sorted so started from index 1
        key = arr[i]
        j = i - 1
        while (j >= 0) and (arr[j] > key):
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key
    return arr