nums = [1,1,2]
n = len(nums)
i = 0
new = []
count = 0
p = nums[i]
q = nums[n-1]
while n!=i+1:
    if p == q:
        count = count + 1
        if p in new:
            continue
        else:
            new.append(p)
    n = n-1
    i = i+1

print (len(nums)-count)
print (new)
        
        
