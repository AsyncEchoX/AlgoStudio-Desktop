class Solution:  # @4 把解法和辅助方法放在同一类中。
    def mergeTwoLists(self, a, b):  # @5
        dummy = Solution.ListNode(0)  # @6
        tail = dummy  # @- 初始结果为空，尾指针先停在哨兵上。
        while a is not None and b is not None:  # @7
            if a.val <= b.val:  # @8
                tail.next = a  # @9
                a = a.next  # @10
            else:  # @11
                tail.next = b  # @12
                b = b.next  # @13
            tail = tail.next  # @15
        tail.next = a if a is not None else b  # @17
        return dummy.next  # @18

    class ListNode:  # @21
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @23 指向后继，末尾是 None
            self.val = val  # @24

    def list(self, a: list[int]):  # @27
        head = None  # @28
        for i in range(len(a) - 1, -1, -1):  # @29
            p = Solution.ListNode(a[i])  # @30
            p.next = head  # @31
            head = p  # @32
        return head  # @34

    def values(self, head) -> list[int]:  # @37
        out = []  # @38
        p = head  # @- 从头节点开始沿 next 遍历。
        while p is not None:  # @39
            out.append(p.val)  # @- 将新元素追加到 out 末尾。
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        return out  # @40
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    data.check(len(a) + len(b) <= 40, '两条链合计最多 40 个节点')
    for row in [a, b]:
        for i in range(1, len(row)):
            data.check(row[i] >= row[i - 1], '每条输入链都需升序')
    return s.values(s.mergeTwoLists(s.list(a), s.list(b)))
