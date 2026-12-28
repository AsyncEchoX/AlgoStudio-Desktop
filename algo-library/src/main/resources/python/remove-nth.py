class Solution:  # @4 把解法和辅助方法放在同一类中。
    def removeNthFromEnd(self, head, n: int):  # @5
        dummy = Solution.ListNode(0)  # @6
        dummy.next = head  # @7
        slow, fast = dummy, dummy  # @8
        for i in range(n):  # @9
            fast = fast.next  # @10
        while fast.next is not None:  # @12
            slow = slow.next  # @13
            fast = fast.next  # @14
        slow.next = slow.next.next  # @16
        return dummy.next  # @17

    class ListNode:  # @20
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @22 指向后继，末尾是 None
            self.val = val  # @23

    def list(self, a: list[int]):  # @26
        head = None  # @27
        for i in range(len(a) - 1, -1, -1):  # @28
            p = Solution.ListNode(a[i])  # @29
            p.next = head  # @30
            head = p  # @31
        return head  # @33

    def values(self, head) -> list[int]:  # @36
        out = []  # @37
        p = head  # @- 从头节点开始沿 next 遍历。
        while p is not None:  # @38
            out.append(p.val)  # @- 将新元素追加到 out 末尾。
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        return out  # @39
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 48, '链表最多演示 48 个节点')
    data.check(len(a) > 0, '删除前链表不能为空')
    n = data.range(data.num(), 1, len(a))
    return s.values(s.removeNthFromEnd(s.list(a), n))
