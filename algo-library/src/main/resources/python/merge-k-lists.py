from heapq import heappop, heappush  # @- heappush 维护小根堆，heappop 取出当前最小项并恢复堆序。
from itertools import count  # @- 生成递增序号，让相等值也能稳定地比较先后。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def mergeKLists(self, lists):  # @5
        ticket = count()  # @- 给相同值的节点排序，避免比较节点对象。
        pq = []  # @6
        dummy = Solution.ListNode(0)  # @7
        tail = dummy  # @- 初始结果为空，尾指针先停在哨兵上。
        for head in lists:  # @8
            if head is not None:  # @9
                heappush(pq, (head.val, next(ticket), head))  # @10
        while pq:  # @13
            p = heappop(pq)[2]  # @14
            tail.next = p  # @15
            tail = p  # @16
            if p.next is not None:  # @17
                heappush(pq, (p.next.val, next(ticket), p.next))  # @18
        return dummy.next  # @21

    class ListNode:  # @24
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @26 指向后继，末尾是 None
            self.val = val  # @27

    def list(self, a: list[int]):  # @30
        head = None  # @31
        for i in range(len(a) - 1, -1, -1):  # @32
            p = Solution.ListNode(a[i])  # @33
            p.next = head  # @34
            head = p  # @35
        return head  # @37

    def values(self, head) -> list[int]:  # @40
        out = []  # @41
        p = head  # @- 从头节点开始沿 next 遍历。
        while p is not None:  # @42
            out.append(p.val)  # @- 将新元素追加到 out 末尾。
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        return out  # @43
# %%
def solve(data, s):
    k = data.range(data.num(), 0, 10)
    size = 0
    heads = [None] * k
    for i in range(k):
        a = data.ints()
        size += len(a)
        data.check(size <= 40, '合计最多 40 项')
        for j in range(1, len(a)):
            data.check(a[j] >= a[j - 1], '每条输入链都要有序')
        heads[i] = s.list(a)
    return s.values(s.mergeKLists(heads))
