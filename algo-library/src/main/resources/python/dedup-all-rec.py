class Solution:  # @4 把解法和辅助方法放在同一类中。
    def deleteDuplicates(self, head):  # @5
        if head is None:  # @6
            return None  # @7
        p = head.next  # @9
        while p is not None and p.val == head.val:  # @10
            p = p.next  # @11
        unique = p is head.next  # @13
        rest = self.deleteDuplicates(p)  # @14
        if not unique:  # @15
            return rest  # @16
        head.next = rest  # @18
        return head  # @19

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
    data.check(len(a) <= 48, '最多演示 48 个节点')
    for i in range(1, len(a)):
        data.check(a[i - 1] <= a[i], '链表必须非递减')
    return s.values(s.deleteDuplicates(s.list(a)))
