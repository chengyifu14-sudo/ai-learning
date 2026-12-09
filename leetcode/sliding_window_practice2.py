def longest_two_kinds(s):
    left=0
    count={}
    best=0
    for right in range(len(s)):
        count[s[right]]=count.get(s[right],0)+1
        while len(count)>2:
            count[s[left]]-=1
            if count[s[left]]==0:
                del count[s[left]]
            left+=1
        best=max(best,right-left+1)
    return best

print(longest_two_kinds("eceba"))   # 3
print(longest_two_kinds("aabbcc"))  # 4
print(longest_two_kinds("aaaa"))    # 4