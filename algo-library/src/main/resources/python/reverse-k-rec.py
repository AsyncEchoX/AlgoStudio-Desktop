class Solution:  # @4 把解法和辅助方法放在同一类中。
    def reverseKGroup(self, head, k: int):  # @5
        end = head  # @6
        for i in range(k):  # @7
            if end is None:  # @8
                return head  # @9
            end = end.next  # @11
        p, prev = head, None  # @13
        while p is not end:  # @14
            next = p.next  # @15
            p.next = prev  # @16
            prev = p  # @17
            p = next  # @18
        suffix = self.reverseKGroup(end, k)  # @20
        head.next = suffix  # @21
        return prev  # @22

    class ListNode:  # @25
        def __init__(self, v: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @27
            self.val = v  # @28 初始后继为 None

    def list(self, values: list[int]):  # @31
        head = None  # @32
        for i in range(len(values) - 1, -1, -1):  # @33
            node = Solution.ListNode(values[i])  # @34
            node.next = head  # @35
            head = node  # @36
        return head  # @38 返回新建链表的首节点，空表返回 None

    def values(self, head) -> list[int]:  # @41
        ans = []  # @42
        while head is not None:  # @43 顺着 next 依次收集，走到 None 结束
            ans.append(head.val)  # @- 将新元素追加到 ans 末尾。
            head = head.next  # @- 当前表头已处理，从下一节点继续。
        return ans  # @44
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 48, '链表最多演示 48 个节点')
    data.check(len(a) > 0, '请至少输入一个节点')
    k = data.range(data.num(), 1, len(a))
    return s.values(s.reverseKGroup(s.list(a), k))
