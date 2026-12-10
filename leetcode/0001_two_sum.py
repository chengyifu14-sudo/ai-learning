# 1. 两数之和
# 方法一：两层循环，O(n²)
class Solution:
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]


# 方法二：字典，O(n)
# 思路：边走边记。先查需要的数出现过没有，没有就把当前数记下
# class Solution:
#     def twoSum(self,nums:List[int],target:int)->List[int]:
#         seen={}
#         for i in range(len(nums)):
#             need=target-nums[i]
#             if need in seen:
#                 return [seen[need],i]
#             seen[nums[i]]=i

"""
LeetCode 1. 两数之和 (Two Sum)

题目：
给定一个整数数组 nums（没有排序）和一个目标值 target，
找出两个数加起来等于 target，返回它们的位置。
题目保证一定有答案，同一个位置不能用两次。

示例：
    nums = [2,7,11,15], target = 9 → 输出 [0,1]
    nums = [3,2,4],     target = 6 → 输出 [1,2]（不能是 [0,0]）

方法：哈希表（字典）
    - "找另一半"：need = target - x，问题变成"need 之前出现过吗"
    - 字典记录 数 → 位置：seen[x] = i
    - 先查、后记：防止自己和自己配对
    - 只走一遍，因为在字典里查找非常快

对比 167：数组排好序 → 双指针；没排序 → 字典

我犯过的错：
    - for x in nums 拿不到位置，要用 for i in range(len(nums))
    - 字典没有 add，要写 seen[x] = i
    - 查的是 x，应该查另一半 need
    - return 里写成了数 x，应该是位置 i
    - 口诀：写完 return 先问一句，题目要的是位置还是数？

时间复杂度：O(n)   空间复杂度：O(n)
"""


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i in range(len(nums)):
            x = nums[i]
            need = target - x
            if need in seen:
                return [seen[need], i]
            seen[x] = i