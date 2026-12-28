class Solution:  # @4 把解法和辅助方法放在同一类中。
    def trainingPlan(self, head, cnt: int):  # @5
        fast = head  # @6
        slow = head  # @7
        for gap in range(cnt):  # @8
            fast = fast.next  # @9
        while fast is not None:  # @11
            fast = fast.next  # @12
            slow = slow.next  # @13
        return slow  # @15

    class ListNode:  # @18
        def __init__(self, v: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @20
            self.val = v  # @21 初始后继为 None

    def list(self, values: list[int]):  # @24
        head = None  # @25
        for i in range(len(values) - 1, -1, -1):  # @26
            node = Solution.ListNode(values[i])  # @27
            node.next = head  # @28
            head = node  # @29
        return head  # @31 返回新建链表的首节点，空表返回 None
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) > 0 and len(a) <= 100, '请输入 1 到 100 个节点')
    k = data.range(data.num(), 1, len(a))
    return s.trainingPlan(s.list(a), k).val
