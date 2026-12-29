class Solution:  # @4 把解法和辅助方法放在同一类中。
    def detectCycle(self, head):  # @5
        slow, fast = head, head  # @6
        while fast is not None and fast.next is not None:  # @7
            slow = slow.next  # @8
            fast = fast.next.next  # @9
            if slow is fast:  # @10
                p = head  # @11
                while p is not slow:  # @12
                    p = p.next  # @13
                    slow = slow.next  # @14
                return p  # @16
        return None  # @19

    class ListNode:  # @22
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @24 指向后继，末尾是 None
            self.val = val  # @25

    def list(self, a: list[int]):  # @28
        head = None  # @29
        for i in range(len(a) - 1, -1, -1):  # @30
            p = Solution.ListNode(a[i])  # @31
            p.next = head  # @32
            head = p  # @33
        return head  # @35

    def cycle(self, a: list[int], pos: int):  # @38
        head = self.list(a)  # @39
        if pos < 0:  # @40
            return head  # @- 返回当前调用的结果 head。
        entry, tail = head, head  # @41
        for i in range(pos):  # @42
            entry = entry.next  # @- 把右侧计算结果保存到 entry。
        while tail.next is not None:  # @43
            tail = tail.next  # @- 尾指针随刚接入的节点向前移动。
        tail.next = entry  # @44
        return head  # @45

    def indexOf(self, head, entry) -> int:  # @48
        if entry is None:  # @49
            return -1  # @- 返回当前调用的结果 -1。
        i = 0  # @50
        while head is not entry:  # @51
            head = head.next  # @- 当前表头已处理，从下一节点继续。
            i += 1  # @- 更新 i，供下一步使用。
        return i  # @52
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 48, '链表最多演示 48 个节点')
    pos = data.range(data.num(), -1, len(a) - 1)
    h = s.cycle(a, pos)
    return s.indexOf(h, s.detectCycle(h))
