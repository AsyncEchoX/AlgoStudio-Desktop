class Solution:  # @4 把解法和辅助方法放在同一类中。
    def addTwoNumbers(self, a, b):  # @5
        dummy = Solution.ListNode(0)  # @6
        tail = dummy  # @- 初始结果为空，尾指针先停在哨兵上。
        carry = 0  # @7
        while a is not None or b is not None or carry != 0:  # @8
            subtotal = carry  # @9
            if a is not None:  # @10
                subtotal += a.val  # @11
                a = a.next  # @12
            if b is not None:  # @14
                subtotal += b.val  # @15
                b = b.next  # @16
            tail.next = Solution.ListNode(subtotal % 10)  # @18
            tail = tail.next  # @19
            carry = subtotal // 10  # @20
        return dummy.next  # @22

    class ListNode:  # @25
        def __init__(self, val: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @27 指向后继，末尾是 None
            self.val = val  # @28

    def list(self, a: list[int]):  # @31
        head = None  # @32
        for i in range(len(a) - 1, -1, -1):  # @33
            p = Solution.ListNode(a[i])  # @34
            p.next = head  # @35
            head = p  # @36
        return head  # @38

    def values(self, head) -> list[int]:  # @41
        out = []  # @42
        p = head  # @- 从头节点开始沿 next 遍历。
        while p is not None:  # @43
            out.append(p.val)  # @- 将新元素追加到 out 末尾。
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        return out  # @44
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    data.check(len(a) + len(b) <= 40, '两条数字链合计最多 40 位')
    for r in [a, b]:
        data.check(len(r) > 0 and (len(r) == 1 or r[len(r) - 1] != 0), '数字链不能为空或带高位零')
        for d in r:
            data.range(d, 0, 9)
    return s.values(s.addTwoNumbers(s.list(a), s.list(b)))
