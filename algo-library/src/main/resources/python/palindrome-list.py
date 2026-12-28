class Solution:  # @4 把解法和辅助方法放在同一类中。
    def isPalindrome(self, head) -> bool:  # @5
        if head is None or head.next is None:  # @6
            return True  # @7
        slow, fast = head, head  # @9
        while fast.next is not None and fast.next.next is not None:  # @10
            slow = slow.next  # @11
            fast = fast.next.next  # @12
        second = self.reverse(slow.next)  # @14
        slow.next = second  # @15
        ok = True  # @16
        p = head  # @- 从头节点开始沿 next 遍历。
        q = second  # @- 把右侧计算结果保存到 q。
        while q is not None:  # @17
            if p.val != q.val:  # @18
                ok = False  # @19
                break  # @20
            p, q = p.next, q.next  # @- 把右侧计算结果保存到 p, q。
        slow.next = self.reverse(second)  # @23
        return ok  # @24

    def reverse(self, p):  # @27
        prev = None  # @28
        while p is not None:  # @29
            next = p.next  # @30
            p.next = prev  # @31
            prev = p  # @32
            p = next  # @33
        return prev  # @35

    class ListNode:  # @38
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @40 指向后继，末尾是 None
            self.val = val  # @41

    def list(self, a: list[int]):  # @44
        head = None  # @45
        for i in range(len(a) - 1, -1, -1):  # @46
            p = Solution.ListNode(a[i])  # @47
            p.next = head  # @48
            head = p  # @49
        return head  # @51
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 48, '链表最多演示 48 个节点')
    return s.isPalindrome(s.list(a))
