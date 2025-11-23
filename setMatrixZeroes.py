

nums = [[0,1,2,0], [1,2,3,4]]
seen_zeroes=[]
flag = False
for i in range(len(nums)):
    for j in range(len(nums[i])):

        if nums[i][j] ==0:
            flag = True
            seen_zeroes.append(j)

        if j in seen_zeroes:
            nums[i][j] = 0  

    if flag == True:
        nums[i] = [0] * len(nums[i])
        flag = False

print(nums)
print(seen_zeroes)
print(len(nums[i]))