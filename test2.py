from typing import List
def longest_streak(k: int, pft_list: List)->int:

    n = len(pft_list)
    lng_idx=0
    prefix_sum = 0
    seen = {}
    for i in range(n):
        prefix_sum = prefix_sum + pft_list[i]

        if prefix_sum not in seen:
            seen[prefix_sum] = i
        
        if prefix_sum == k:
            lng_idx = i+1
        
        if prefix_sum - k in seen:
            lng_idx = max(lng_idx , i  - seen[prefix_sum-k])
    
    return lng_idx

print(longest_streak(100, [100, -50, 200]))