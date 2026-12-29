class Solution:  # @4 把解法和辅助方法放在同一类中。
    def addTwoNumbers(self, a, b):  # @5
        head = self.add(a, b, 0)  # @6
        return head  # @7

    def add(self, a, b, carry: int):  # @9
        if a is None and b is None and carry == 0:  # @10
            return None  # @11
        subtotal = carry + (0 if a is None else a.val) + (0 if b is None else b.val)  # @13
        digit = Solution.ListNode(subtotal % 10)  # @14
        high = self.add(None if a is None else a.next, None if b is None else b.next, subtotal // 10)  # @15
        digit.next = high  # @16
        return digit  # @17

    class ListNode:  # @20
        def __init__(self, v: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @22
            self.val = v  # @23 初始后继为 None

    def list(self, values: list[int]):  # @26
        head = None  # @27
        for i in range(len(values) - 1, -1, -1):  # @28
            node = Solution.ListNode(values[i])  # @29
            node.next = head  # @30
            head = node  # @31
        return head  # @33 返回新建链表的首节点，空表返回 None

    def values(self, head) -> list[int]:  # @36
        ans = []  # @37
        while head is not None:  # @38 顺着 next 依次收集，走到 None 结束
            ans.append(head.val)  # @- 将新元素追加到 ans 末尾。
            head = head.next  # @- 当前表头已处理，从下一节点继续。
        return ans  # @39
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
