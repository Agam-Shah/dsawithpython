def tetranacci_sequence(n:int) -> int:

    num = [1,2,3,4]

    if n < 1:
        return -1
    if n <= 4:
        return num[n-1]

    for i in range(4,n):
        ele = num[i-4] + num[i-3] + num[i-2] + num[i-1]
        num.append(ele)
    
    return num[n-1]

print(tetranacci_sequence(8))