# 链表基础：遍历和数节点
# 思路：cur 从 head 出发，每次 cur = cur.next，走到 None 停止
# 用 cur 去走，head 留在原地记住开头
#
# 我犯过的错：
#   1. 参数写成 value，下面却用 val，名字要一致
#   2. head[0] 不行，head 本身就是第一个节点
#   3. 0. 是小数，计数要用 0
class ListNode:
    def __init__(self,val=0,next=None):
        self.val=val
        self.next=next
head=ListNode(1,ListNode(2,ListNode(3)))
cur=head
while cur:
    print(cur.val)
    cur=cur.next
count = 0           # 从几开始数？
cur = head          # 回到开头
while cur :         # 只要还站在节点上
    count +=1       # 数一个
    cur=cur.next           # 往后走一步
print(count)        # 不缩进，数完再打印