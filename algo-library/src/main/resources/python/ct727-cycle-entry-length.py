class Solution:  # @4 把解法和辅助方法放在同一类中。
    def detectCycle(self, head):  # @5
        slow, fast = head, head  # @6
        while fast is not None and fast.next is not None:  # @7
            slow = slow.next  # @8
            fast = fast.next.next  # @9
            if slow is not fast:  # @10
                continue  # @- 跳过本轮剩余代码，进入下一轮。
            length = 1  # @11
            p = slow.next  # @- 把右侧计算结果保存到 p。
            while p is not slow:  # @12
                length += 1  # @13
                p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
            lead = head  # @15
            for i in range(length):  # @16
                lead = lead.next  # @17
            while lead is not head:  # @19
                head = head.next  # @20
                lead = lead.next  # @21
            return head  # @23
        return None  # @25

    class ListNode:  # @28
        def __init__(self, v: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @30
            self.val = v  # @31 初始后继为 None

    def list(self, values: list[int]):  # @34
        head = None  # @35
        for i in range(len(values) - 1, -1, -1):  # @36
            node = Solution.ListNode(values[i])  # @37
            node.next = head  # @38
            head = node  # @39
        return head  # @41 返回新建链表的首节点，空表返回 None

    def cycle(self, a: list[int], pos: int):  # @45
        head = self.list(a)  # @46
        if pos < 0:  # @47
            return head  # @- 返回当前调用的结果 head。
        entry, tail = head, head  # @48
        for i in range(pos):  # @49
            entry = entry.next  # @- 把右侧计算结果保存到 entry。
        while tail.next is not None:  # @50
            tail = tail.next  # @- 尾指针随刚接入的节点向前移动。
        tail.next = entry  # @51
        return head  # @52

    def indexOf(self, head, entry) -> int:  # @55
        if entry is None:  # @56
            return -1  # @- 返回当前调用的结果 -1。
        i = 0  # @57
        while head is not entry:  # @58
            head = head.next  # @- 当前表头已处理，从下一节点继续。
            i += 1  # @- 更新 i，供下一步使用。
        return i  # @59
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 48, '链表最多演示 48 个节点')
    pos = data.range(data.num(), -1, len(a) - 1)
    h = s.cycle(a, pos)
    return s.indexOf(h, s.detectCycle(h))
