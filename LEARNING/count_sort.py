''' Count Sort '''

def count_sort(arr):
    max_val = max(arr)
    count_arr = [0] * (max_val + 1)
    
    for i in arr:
        count_arr[i] += 1
        
    result = []
    for i in range(len(count_arr)):
        result.extend([i] * count_arr[i])
        
    return result