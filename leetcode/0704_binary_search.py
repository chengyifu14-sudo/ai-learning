"""
LeetCode 704. 二分查找 (Binary Search)

题目：
给定一个从小到大排好序的整数数组 nums 和一个目标值 target。
如果 target 存在，返回它的位置；否则返回 -1。

示例：
    nums = [-1,0,3,5,9,12], target = 9 → 输出 4
    nums = [-1,0,3,5,9,12], target = 2 → 输出 -1

方法：二分查找
    - 前提：数组必须排好序
    - 每次看中间 mid，中间的太小 → 去右边（left = mid + 1）
                      中间的太大 → 去左边（right = mid - 1）
    - 一次排除一半
    - while left <= right（有等号：只剩一个数时也要检查）

口诀：比大小用 nums[mid]，移指针用 mid

我犯过的错：
    - mid 算在了 while 外面，只算了一次（要每轮重新算）
    - 拿位置 mid 去和 target 比，应该用 nums[mid]
    - 找到时 return True，题目要返回位置 mid
    - left += 1 每次只移一格，就不是二分了
    - 改成了 nums[mid]+1，又改过头：指针要赋位置 mid+1

时间复杂度：O(log n)   空间复杂度：O(1)
"""


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1