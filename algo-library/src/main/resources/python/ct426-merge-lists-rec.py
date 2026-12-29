class Solution:  # @4 把解法和辅助方法放在同一类中。
    def mergeTwoLists(self, a, b):  # @5
        if a is None or b is None:  # @6
            return b if a is None else a  # @7
        if a.val <= b.val:  # @10
            first = a  # @11
            a = a.next  # @12
        else:  # @13
            first = b  # @14
            b = b.next  # @15
        rest = self.mergeTwoLists(a, b)  # @17
        first.next = rest  # @18
        return first  # @19

    class ListNode:  # @22
        def __init__(self, v: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @24
            self.val = v  # @25 初始后继为 None

    def list(self, values: list[int]):  # @28
        head = None  # @29
        for i in range(len(values) - 1, -1, -1):  # @30
            node = Solution.ListNode(values[i])  # @31
            node.next = head  # @32
            head = node  # @33
        return head  # @35 返回新建链表的首节点，空表返回 None

    def values(self, head) -> list[int]:  # @38
        ans = []  # @39
        while head is not None:  # @40 顺着 next 依次收集，走到 None 结束
            ans.append(head.val)  # @- 将新元素追加到 ans 末尾。
            head = head.next  # @- 当前表头已处理，从下一节点继续。
        return ans  # @41
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    data.check(len(a) + len(b) <= 40, '两条链合计最多 40 个节点')
    for row in [a, b]:
        for i in range(1, len(row)):
            data.check(row[i] >= row[i - 1], '每条输入链都需升序')
    return s.values(s.mergeTwoLists(s.list(a), s.list(b)))
