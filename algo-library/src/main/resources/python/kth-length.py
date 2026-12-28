class Solution:  # @4 把解法和辅助方法放在同一类中。
    def trainingPlan(self, head, k: int):  # @5
        length = 0  # @6
        cur = head  # @- 从表头开始处理链表。
        while cur is not None:  # @7
            length += 1  # @8
            cur = cur.next  # @- 当前节点处理完毕，转向它的后继。
        p = head  # @10
        for i in range(length - k):  # @11
            p = p.next  # @12
        return p  # @14

    class ListNode:  # @17
        def __init__(self, v: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @19
            self.val = v  # @20 初始后继为 None

    def list(self, values: list[int]):  # @23
        head = None  # @24
        for i in range(len(values) - 1, -1, -1):  # @25
            node = Solution.ListNode(values[i])  # @26
            node.next = head  # @27
            head = node  # @28
        return head  # @30 返回新建链表的首节点，空表返回 None
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) > 0 and len(a) <= 100, '请输入 1 到 100 个节点')
    k = data.range(data.num(), 1, len(a))
    return s.trainingPlan(s.list(a), k).val
