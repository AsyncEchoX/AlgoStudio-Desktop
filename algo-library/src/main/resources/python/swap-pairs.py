class Solution:  # @4 把解法和辅助方法放在同一类中。
    def swapPairs(self, head):  # @5
        dummy = Solution.ListNode(0)  # @6
        dummy.next = head  # @7
        before = dummy  # @8
        while before.next is not None and before.next.next is not None:  # @9
            a = before.next  # @10
            b = a.next  # @- 把右侧计算结果保存到 b。
            a.next = b.next  # @11
            b.next = a  # @12
            before.next = b  # @13
            before = a  # @14
        return dummy.next  # @16

    class ListNode:  # @19
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @21 指向后继，末尾是 None
            self.val = val  # @22

    def list(self, a: list[int]):  # @25
        head = None  # @26
        for i in range(len(a) - 1, -1, -1):  # @27
            p = Solution.ListNode(a[i])  # @28
            p.next = head  # @29
            head = p  # @30
        return head  # @32

    def values(self, head) -> list[int]:  # @35
        out = []  # @36
        p = head  # @- 从头节点开始沿 next 遍历。
        while p is not None:  # @37
            out.append(p.val)  # @- 将新元素追加到 out 末尾。
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        return out  # @38
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 48, '链表最多演示 48 个节点')
    return s.values(s.swapPairs(s.list(a)))
