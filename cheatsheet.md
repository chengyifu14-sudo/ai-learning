## 一、代码前的思考
1，拿到一道题，想骨架的三个问题是什么？
首先看我最终想要的是什么，然后看我需要遍历什么内容，最后看我需要哪些变量

2.这件事做几次，就……”，这句规则后半句是什么？
passed = [] 整个程序只做 1 次，所以放在for循环前
all_pass = True 每个学生做 1 次，所以放在第一层for循环里
if score < 60 每个成绩做 1 次，所以放在第二层for循环里
总结：如果只做一次，放到循环外 ；如果对每个变量都做一次，则放在循环里。如果对每个变量的变量都做一次，则放到第二层for循环里

## 二、三个模版
1.字典计数模板(针对字典或列表里的内容进行计数)
```python
result={}
for x in 数据列表:
    if x in result:
        result[x]+=1
    else:
        result[x]=1
print(result)
```

2.标记变量模板（要求统计满足哪些条件时的数据）
```python
for  name, score in 数据字典   :
    all_passed=True
    for 具体数据 in score
        if       :
            all_passed=False
    if  all_passed:
        结果应该需要的内容
print()
```

3.打擂台模板（通过比较后得到最高或最低）
```python
high_num=None
high_name=None
先算出数值
for num,name in 数据字典：
    if high_num is None or num > high_num:
        high_num=num
        high_name=name
print()
```



 pairs = {')': '(', ']': '[', '}': '{'}

if ch in pairs:                                   # 遇到右括号
    if len(stack) == 0 or stack[-1] != pairs[ch]: # 栈是空的，或者栈顶不配对
        return False
    stack.pop()                                   # 配对成功，拿走栈顶的左括号


    def ping(self, t):
    self.q.append(t)                  # 新请求排到队尾
    while self.q[0] < t - 3000:       # 队头太老（早于 t-3000）
        self.q.popleft()              # 把它移出队列
    return len(self.q)                # 剩下的就是最近 3000 毫秒内的请求

    def containsDuplicate(self, nums):
    seen = set()
    for num in nums:
        if num in seen:      # 之前见过这个数
            return True      # 有重复
        seen.add(num)        # 没见过，就记下来
    return False             # 全部查完都没有重复

特征值 = 数据在这个方向上的方差。
特征值越大，数据在这个方向上分布得越开，包含的信息越多，这个主成分就越重要。
占比 = vals / vals.sum()。

全部同号 → 表达“总量”，比如身材数据里的“体型大小”。
正负混合 → 表达“对比”，比如成绩里的“偏理 vs 偏文”、便利店里的“冷 vs 热”。


## 四、双指针和滑动窗口

### 1. 相向双指针
**一句话：** 两个指针从两头往中间走，碰面就停；用于首尾比较或交换（反转、回文）。
**例题：** 344 反转字符串、125 验证回文串

```python
left = 0
right = len(nums)-1
while left<right:
    # 比较或交换 nums[left] 和 nums[right]
    nums[left],nums[right]=nums[right],nums[left]
    left+=1
    right-=1
    
```

### 2. 同向双指针
**一句话：** 原地留下想要的元素，保持原来的顺序；slow 记住下一个要放的位置
**例题：** 27、283 移动零

```python
slow = 0
for i in range(len(nums)):
    if nums[i]!=0:
        nums[slow]=nums[i]
        slow+=1
```

### 3. 固定滑动窗口
**一句话：** 窗口长度固定为 k，每滑一格进一个、出一个；用于“连续 k 个数”的最大和或平均值。
**例题：** 643 子数组最大平均数

```python
window = sum(nums[:k])         # 第一个窗口
best = window
for i in range(k, len(nums)):
    window = window + nums[i] - nums[i-k]
    best = max(best,window)
```

### 4. 可变滑动窗口
**一句话：** c、窗口长度变化，要找到满足条件的最小或最大区间
**例题：** 209 长度最小的子数组
**三步：** __进_ → _记录__ → _缩__

```python
left = 0
window = 0
best = float('inf')
for right in range(len(nums)):
    window+=nums[right]                    # 进
    while window>=target:
        window-=nums[left]      
        best=min(best,right-left+1)        # 记录  
        left+=1                            # 缩
if best == float('inf'):
    return 0
return best       
        

```

### 5. 看到题目说……就想到……
| 题目说 | 想到 | 例题 |
|---|---|---|
| 两头往中间比、反转 | 相向双指针 | 344、125 |
| 原地删除、挪动，顺序不变 | 同向双指针 | 27、283 |
| 连续 k 个数 | 固定滑动窗口 | 643 |
| 满足条件的最短/最长连续一段 | 可变滑动窗口 | 209 |
| 有没有重复、见没见过 | 集合 set | 217、349 |
| 最近一个、配对、撤销 | 栈 | 20、682 |
| 先来先走、最近一段时间 | 队列 deque | 933 |
| 每个元素出现几次 | 字典计数 | 242 |

### 6. 我的易错点
**return 放在哪**
- 看到一半就能确定答案 → 放在循环里（217 发现重复、125 发现不相等）
- 要全部看完才知道 → 放在循环外，和 for 对齐（209 找最短）

**下标和 range**
- 最后一个元素的下标：`len(nums) - 1`
- range 走到最后：`range(len(nums))`，不减 1

**指针移动**
- 相向：`left += 1`，`right -= 1`，往中间靠
- 碰面就停：`while left < right`，不是 `<=`

**滑动窗口**
- `window` 是和，用来判断合不合格；`best` 是长度，用 `right - left + 1`
- 求最小值：best 初始用 `float('inf')`；求最大值：初始用 0 或很小的数
- 缩窗口两步都要写：`window -= nums[left]` 和 `left += 1`
- 先记录，再缩

**其他**
- 变量名前后要一样（`window` 不要写成 `windows`）
- 判断相等用 `==`，赋值用 `=`
- 题目要求原地修改：不要新建列表，用 `nums[slow] = x`
- 题目要求返回值：用 `return`，不要用 `print`
- 空集合用 `set()`，`{}` 是空字典

## 第三周（11/16～11/22）

**做了什么：**
- 双指针：125、283；滑动窗口：643、209
- 空白重写 283、643，都通过了
- Pandas 入门：筛选、排序、groupby
- 速查表第四部分

**学会了什么：**
- 相向双指针、同向双指针、固定窗口、可变窗口四个模板
- return 放在循环里还是外面
- Pandas 里“挑出”用筛选，“每个”用 groupby

**最大的困难：**
- 看得懂，但从空白开始写不出来

**解决办法：**
- 先写中文步骤，再写代码
- 隔一两天空白重写

**下周（考试周）计划：**
- 每天 15 分钟，空白重写一道做过的题

## 3. 栈、队列、集合

### 栈（后进先出，像一摞盘子）
- 建一个空栈：stack = []
- 放进去：stack.append(x)
- 拿出最后一个：stack.pop()
- 看最后一个（不拿出）：stack[-1]
- 典型题 20 有效的括号：遇到左括号就放进栈；遇到右括号，就和栈顶比，配对就 pop，不配对就 False；最后栈空了才是 True

### 队列（先进先出，像排队）
- from collections import deque
- 建队列：q = deque()
- 从后面进：q.append(x)
- 从前面出：q.popleft()
- 典型题 933：新请求从后面进，太旧的从前面踢掉，最后返回队列长度

### 集合（不重复、查找快）
- 建空集合：seen = set()（不能用 {}，那是空字典）
- 加入：seen.add(x)
- 删除：seen.remove(x)
- 判断在不在：x in seen
- 典型题 217：见过就 return True，没见过就 add，全看完 return False

## 4. 补充

### 识别信号
- 连续 + 最长/最短 + 条件 → 滑动窗口
- 排好序 + 找一个数 / 找位置 → 二分查找

### 滑动窗口：记录写在哪（原则：窗口合格时记录）
- 求最短：合格了主动缩，边缩边记（while 里）
- 求最长：不合格被迫缩，缩完再记（while 外）

### 二分查找模板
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
return -1        # 35 题改成 return left

- 口诀：比大小用 nums[mid]，移指针用 mid
- 没找到时 left 停在：第一个比 target 大的位置（插入位置）
- 前提：数组必须排好序

## 5. Pandas
| 想做的事 | 写法 |
|---|---|
| 导入 | import pandas as pd |
| 建表 | df = pd.DataFrame(字典) |
| 取一列 / 取多列 | df["A"] / df[["A","B"]] |
| 新增一列 | df["C"] = df["A"] * df["B"] |
| 筛选（一个条件） | df[df["A"] > 50] |
| 筛选（并且 / 或者） | df[(条件1) & (条件2)] / 用 \| |
| 排序取前 3 | df.sort_values("A", ascending=False).head(3) |
| 每个类别求和 | df.groupby("类别")["A"].sum() |
| 找最多的那一类 | 先 groupby 求和，再 sort_values(ascending=False).head(1) |

- 口诀："挑出"用筛选，"每个"用 groupby
- 坑：只写条件得到的是一列 True/False，要外面套 df[ ]；head(1) 不等于最大值
- Jupyter 一个格子只显示最后一行，一个格子放一个任务

## 6. 补充常见错误
- left=o（字母 o），应该是数字 0
- nums(mid) 用了小括号，取元素要用中括号 nums[mid]

- 位置从 0 开始：最后一个位置 = len - 1；range 直接用 len（不 -1）
- 括号：() 调用函数，[] 取元素 / 建列表，{} 建字典
- return 一执行，函数立刻结束
- return 放哪：中途能下结论 → 循环里；必须全看完 → 循环外
- "全部都满足"的题：循环里抓反例 return False，循环外 return True
- 三选一用 if / elif / else；互不相关才连写 if
- while：条件成立就一直做，循环里要让条件有机会变成不成立
- 起始值：求和从 0，拼字符串从 ""，求最小从 float('inf')，求最大从 0
- min(a, b) / max(a, b)：两个数里取小的 / 大的
- 缩进决定代码属于谁

### 字符串
- ch.isalnum()：是字母或数字吗
- ch.lower()：变小写
- s[a:b]：切片，取第 a 到 b-1 个

### 字典（数东西用）
- 建空字典：count = {}
- 加一个：count[x] = count.get(x, 0) + 1
- 删除：del count[x]
- 有几种：len(count)
- 典型题 242 有效的字母异位词：两个字符串分别数每个字母有几个，再比较两个字典是否相等


| 方法 | 题目 |
|---|---|
| 相向双指针 | 344 反转、125 回文、167 两数之和 II |
| 同向双指针 | 283 移动零 |
| 固定窗口 | 643 |
| 可变窗口 | 209 最短、3 最长 |
| 栈 / 队列 | 20、933 |
| 集合 / 字典 | 217、242 |
| 二分查找 | 704、35 |