class Solution:  # @4 把解法和辅助方法放在同一类中。
    def detectCycle(self, head):  # @5
        seen = set()  # @6
        p = head  # @- 从头节点开始沿 next 遍历。
        while p is not None:  # @7
            if p in seen:  # @8
                return p  # @9
            seen.add(p)  # @11
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        return None  # @13

    class ListNode:  # @16
        def __init__(self, v: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @18
            self.val = v  # @19 初始后继为 None

    def list(self, values: list[int]):  # @22
        head = None  # @23
        for i in range(len(values) - 1, -1, -1):  # @24
            node = Solution.ListNode(values[i])  # @25
            node.next = head  # @26
            head = node  # @27
        return head  # @29 返回新建链表的首节点，空表返回 None

    def cycle(self, a: list[int], pos: int):  # @33
        head = self.list(a)  # @34
        if pos < 0:  # @35
            return head  # @- 返回当前调用的结果 head。
        entry, tail = head, head  # @36
        for i in range(pos):  # @37
            entry = entry.next  # @- 把右侧计算结果保存到 entry。
        while tail.next is not None:  # @38
            tail = tail.next  # @- 尾指针随刚接入的节点向前移动。
        tail.next = entry  # @39
        return head  # @40

    def indexOf(self, head, entry) -> int:  # @43
        if entry is None:  # @44
            return -1  # @- 返回当前调用的结果 -1。
        i = 0  # @45
        while head is not entry:  # @46
            head = head.next  # @- 当前表头已处理，从下一节点继续。
            i += 1  # @- 更新 i，供下一步使用。
        return i  # @47
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 48, '链表最多演示 48 个节点')
    pos = data.range(data.num(), -1, len(a) - 1)
    h = s.cycle(a, pos)
    return s.indexOf(h, s.detectCycle(h))
