class Solution:  # @4 把解法和辅助方法放在同一类中。
    def hasCycle(self, head) -> bool:  # @5
        slow, fast = head, head  # @6
        while fast is not None and fast.next is not None:  # @7
            slow = slow.next  # @8
            fast = fast.next.next  # @9
            if slow is fast:  # @10
                return True  # @11
        return False  # @14

    class ListNode:  # @17
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @19 指向后继，末尾是 None
            self.val = val  # @20

    def list(self, a: list[int]):  # @23
        head = None  # @24
        for i in range(len(a) - 1, -1, -1):  # @25
            p = Solution.ListNode(a[i])  # @26
            p.next = head  # @27
            head = p  # @28
        return head  # @30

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
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 48, '链表最多演示 48 个节点')
    pos = data.range(data.num(), -1, len(a) - 1)
    return s.hasCycle(s.cycle(a, pos))
