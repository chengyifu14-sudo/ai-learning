# 练习 2：最多包含 2 种不同字符的最长子串
# 方法：滑动窗口 + 字典计数
# 顺序：进 → 缩 → 记
#   进：count[s[right]] = count.get(s[right], 0) + 1
#   缩：while len(count) > 2，减 → 次数为 0 就 del → left += 1
#   记：best = max(best, right - left + 1)，写在 while 外面
#
# 我犯过的错：
#   1. 字典和集合混用：dict 没有 add / remove，删除要用 del
#   2. 缩窗口用了 if，应该用 while（要一直缩到合法为止）
#   3. 写成 s[left] -= 1，要减的是次数 count[s[left]]
#   4. left += 1 放在判断前面，要先处理当前字符，再移 left
#   5. get[...] / max{...}：函数要用圆括号 ( )
#   6. best 没缩进到 for 里面
def longest_two_kinds(s):
    count = {}
    left = 0
    best = 0
    for right in range(len(s)):
        count[s[right]] = count.get(s[right], 0) + 1
        while len(count) > 2:
            count[s[left]] -= 1
            if count[s[left]] == 0:
                del count[s[left]]
            left += 1
        best = max(best, right - left + 1)
    return best

print(longest_two_kinds("eceba"))    # 应该输出 3
print(longest_two_kinds("ccaabbb"))  # 应该输出 5