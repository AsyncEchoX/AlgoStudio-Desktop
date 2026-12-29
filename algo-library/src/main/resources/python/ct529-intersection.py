class Solution:  # @4 把解法和辅助方法放在同一类中。
    def getIntersectionNode(self, headA, headB):  # @5
        p, q = headA, headB  # @6
        while p is not q:  # @7 交点或共同的 None 都能使循环停止
            p = headB if p is None else p.next  # @8
            q = headA if q is None else q.next  # @9
        return p  # @11

    class ListNode:  # @14
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @16 指向后继，末尾是 None
            self.val = val  # @17

    def list(self, a: list[int]):  # @20
        head = None  # @21
        for i in range(len(a) - 1, -1, -1):  # @22
            p = Solution.ListNode(a[i])  # @23
            p.next = head  # @24
            head = p  # @25
        return head  # @27

    def prefix(self, a: list[int], tail):  # @30
        for i in range(len(a) - 1, -1, -1):  # @31
            p = Solution.ListNode(a[i])  # @32
            p.next = tail  # @33
            tail = p  # @34
        return tail  # @36

    def position(self, p, target) -> int:  # @39
        if target is None:  # @40
            return -1  # @- 返回当前调用的结果 -1。
        i = 0  # @41
        while p is not target:  # @42
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
            i += 1  # @- 更新 i，供下一步使用。
        return i  # @43
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    c = data.ints()
    data.check(len(a) + len(b) + len(c) <= 40, '三段合计最多 40 个节点')
    tail = s.list(c)
    ha = s.prefix(a, tail)
    hb = s.prefix(b, tail)
    return s.position(ha, s.getIntersectionNode(ha, hb))
