class Solution:  # @4 把解法和辅助方法放在同一类中。
    def reverseKGroup(self, head, k: int):  # @5
        dummy = Solution.ListNode(0)  # @6
        dummy.next = head  # @7
        before = dummy  # @8
        while True:  # @9
            end = before  # @10
            i = 0  # @- 下标从第一项开始，空输入会直接跳过循环。
            while i < k and end is not None:  # @11
                end = end.next  # @12
                i += 1  # @- 更新 i，供下一步使用。
            if end is None:  # @14
                break  # @- 结束当前循环，转到循环之后。
            first, after = before.next, end.next  # @15
            prev, cur = after, first  # @16
            while cur is not after:  # @17
                next = cur.next  # @18
                cur.next = prev  # @19
                prev = cur  # @20
                cur = next  # @21
            before.next = prev  # @23
            before = first  # @24
        return dummy.next  # @26

    class ListNode:  # @29
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @31 指向后继，末尾是 None
            self.val = val  # @32

    def list(self, a: list[int]):  # @35
        head = None  # @36
        for i in range(len(a) - 1, -1, -1):  # @37
            p = Solution.ListNode(a[i])  # @38
            p.next = head  # @39
            head = p  # @40
        return head  # @42

    def values(self, head) -> list[int]:  # @45
        out = []  # @46
        p = head  # @- 从头节点开始沿 next 遍历。
        while p is not None:  # @47
            out.append(p.val)  # @- 将新元素追加到 out 末尾。
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        return out  # @48
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 48, '链表最多演示 48 个节点')
    data.check(len(a) > 0, '请至少输入一个节点')
    k = data.range(data.num(), 1, len(a))
    return s.values(s.reverseKGroup(s.list(a), k))
