from typing import List

def longestsubarray(nums: List, k: int) -> int:
    res = 0
    prefixsum_seen={}
    prefixsum=0
    for i in range(len(nums)):
        
        prefixsum +=nums[i]

        if prefixsum == k:
            res = i+1

        if prefixsum-k not in prefixsum_seen:
            prefixsum_seen[prefixsum] = i

        else:
            res = i+1

    return  res














print(longestsubarray([10, -10, 20, 30], k = 5))

##[-5, 8, -14, 2, 4, 12], k = -5