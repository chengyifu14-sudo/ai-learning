# LeetCode 128. 最长连续序列
# 方法：哈希集合 + 只从起点往后数
# 思路：
#   1. 把 nums 放进 set，查「在不在」只要 O(1)
#   2. x-1 不在 set 里 → x 是起点（if，判断一次）
#   3. 从起点往后数：cur+1 在就继续（while，一直数到断）
#   4. 数完再更新 best（和 while 对齐）
# 为什么只从起点数：每个数最多被数一次，总共 O(n)
#
# 我犯过的错：
#   1. 写成 in set，要用自己的变量 num_set（set 是类型名）
#   2. 往后数用了 if，应该用 while
#   3. 写成 x+1，往后数的是 cur+1（x 不会变）
#   4. max(0, length)，要跟 best 比
#   5. best 放在里层，nums=[5] 时不会更新

class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set = set(nums)
        best = 0
        for x in num_set:
            if x - 1 not in num_set:
                cur = x
                length = 1
                while cur + 1 in num_set:
                    cur += 1
                    length += 1
                best = max(best, length)
        return best