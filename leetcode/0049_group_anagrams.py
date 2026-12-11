"""
LeetCode 49. 字母异位词分组 (Group Anagrams)

题目：
给一组单词，把字母异位词（字母相同、顺序不同）分到同一组。

示例：
    输入 ["eat","tea","tan","ate","nat","bat"]
    输出 [["eat","tea","ate"], ["tan","nat"], ["bat"]]

方法：哈希表（字典），值是列表
    - 像分类箱子：键是标签，值是箱子里的单词列表
    - 标签：把单词的字母排序再拼回字符串，"".join(sorted(x))
      "eat"、"tea"、"ate" 的标签都是 "aet"
    - 没有箱子先建空列表，再 append 原来的单词
    - 最后 list(groups.values()) 取出所有箱子

我犯过的错：
    - 变量名加了引号："strs"、"key" 变成了固定文字
    - 对整组 strs 排序，应该对这一个单词 x 排序
    - sorted 得到的是列表，不能当字典的键，要 "".join 拼回字符串
    - if key in groups 少了 not
    - append 了排序后的字母，应该放原来的单词 x

时间复杂度：O(n · k log k)，k 是单词长度   空间复杂度：O(n · k)
"""


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}
        for x in strs:
            key = "".join(sorted(x))
            if key not in groups:
                groups[key] = []
            groups[key].append(x)
        return list(groups.values())