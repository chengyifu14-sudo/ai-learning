"""
LeetCode 35. 搜索插入位置 (Search Insert Position)

题目：
给定一个从小到大排好序的数组 nums 和一个目标值 target。
找到 target 就返回它的位置；找不到，就返回它应该插入的位置（插入后数组仍然有序）。

示例：
    nums = [1,3,5,6], target = 5 → 输出 2（找到了）
    nums = [1,3,5,6], target = 2 → 输出 1（插在 1 和 3 之间）
    nums = [1,3,5,6], target = 7 → 输出 4（插在最后）

方法：二分查找（704 只改最后一行）
    - 找到了 → return mid（在循环里）
    - 没找到 → 循环结束后 return left（插入位置）
    - 为什么是 left：没找到时 left 和 right 交叉，
      right 停在最后一个比 target 小的数，
      left 停在第一个比 target 大的数，也就是插入位置

我犯过的错：
    - 先用 for 循环或 if target in nums 检查在不在（不需要，二分本身就会查，而且那样就不是二分了）
    - left=o（字母 o），应该是数字 0
    - nums(mid) 用了小括号，取元素要用中括号 nums[mid]
    - 连写三个 if，三选一应该用 if / elif / else

时间复杂度：O(log n)   空间复杂度：O(1)
"""


class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] < target:
                left = mid + 1
            elif nums[mid] > target:
                right = mid - 1
            else:
                return mid
        return left