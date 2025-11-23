
def find_long_substring(s : str) -> int:
    longst_len = 0
    seen ={}
    left = 0
    
    for right, char in enumerate(s):
        if char in seen:
            left = max(left,seen[char] +1)
        seen[char] = right
        longst_len = max(longst_len, right-left+1)
    
    return longst_len

print(find_long_substring("abefgaebc"))