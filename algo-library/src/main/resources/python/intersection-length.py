class Solution:  # @4 把解法和辅助方法放在同一类中。
    def getIntersectionNode(self, a, b):  # @5
        diff = 0  # @6
        p = a  # @- 把右侧计算结果保存到 p。
        while p is not None:  # @7
            diff += 1  # @- 更新 diff，供下一步使用。
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        p = b  # @- 把右侧计算结果保存到 p。
        while p is not None:  # @8
            diff -= 1  # @- 更新 diff，供下一步使用。
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        while diff > 0:  # @9
            a = a.next  # @10
            diff -= 1  # @11
        while diff < 0:  # @13
            b = b.next  # @14
            diff += 1  # @15
        while a is not b:  # @17
            a = a.next  # @18
            b = b.next  # @19
        return a  # @21

    class ListNode:  # @24
        def __init__(self, v: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @26
            self.val = v  # @27 初始后继为 None

    def list(self, values: list[int]):  # @30
        head = None  # @31
        for i in range(len(values) - 1, -1, -1):  # @32
            node = Solution.ListNode(values[i])  # @33
            node.next = head  # @34
            head = node  # @35
        return head  # @37 返回新建链表的首节点，空表返回 None

    def prefix(self, a: list[int], tail):  # @41
        for i in range(len(a) - 1, -1, -1):  # @42
            p = Solution.ListNode(a[i])  # @43
            p.next = tail  # @44
            tail = p  # @45
        return tail  # @47

    def position(self, p, target) -> int:  # @50
        if target is None:  # @51
            return -1  # @- 返回当前调用的结果 -1。
        i = 0  # @52
        while p is not target:  # @53
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
            i += 1  # @- 更新 i，供下一步使用。
        return i  # @54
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
