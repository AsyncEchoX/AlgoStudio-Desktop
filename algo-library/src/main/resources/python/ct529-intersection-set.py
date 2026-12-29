class Solution:  # @4 把解法和辅助方法放在同一类中。
    def getIntersectionNode(self, a, b):  # @5
        seen = set()  # @6
        p = a  # @- 把右侧计算结果保存到 p。
        while p is not None:  # @7
            seen.add(p)  # @8
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        p = b  # @- 把右侧计算结果保存到 p。
        while p is not None:  # @10
            if p in seen:  # @11
                return p  # @12
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        return None  # @15

    class ListNode:  # @18
        def __init__(self, v: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @20
            self.val = v  # @21 初始后继为 None

    def list(self, values: list[int]):  # @24
        head = None  # @25
        for i in range(len(values) - 1, -1, -1):  # @26
            node = Solution.ListNode(values[i])  # @27
            node.next = head  # @28
            head = node  # @29
        return head  # @31 返回新建链表的首节点，空表返回 None

    def prefix(self, a: list[int], tail):  # @35
        for i in range(len(a) - 1, -1, -1):  # @36
            p = Solution.ListNode(a[i])  # @37
            p.next = tail  # @38
            tail = p  # @39
        return tail  # @41

    def position(self, p, target) -> int:  # @44
        if target is None:  # @45
            return -1  # @- 返回当前调用的结果 -1。
        i = 0  # @46
        while p is not target:  # @47
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
            i += 1  # @- 更新 i，供下一步使用。
        return i  # @48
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
