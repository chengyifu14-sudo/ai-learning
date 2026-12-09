def longest_substring(s):
    # 返回最长的无重复子串，比如 "abcabcbb" 返回 "abc"
    left=0
    best=0
    start=0
    seen=set()
    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left+=1
        seen.add(s[right])
        if right-left+1>best:
            start=left
            best=right-left+1
    return s[start:start+best]



print(longest_substring("abcabcbb"))  # abc
print(longest_substring("pwwkew"))    # wke
print(longest_substring("SWEW"))      # SWE