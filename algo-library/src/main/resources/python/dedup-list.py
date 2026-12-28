class Solution:  # @4 把解法和辅助方法放在同一类中。
    def deleteDuplicates(self, head):  # @5
        cur = head  # @6
        while cur is not None and cur.next is not None:  # @7
            if cur.val == cur.next.val:  # @8
                cur.next = cur.next.next  # @9
            else:  # @10
                cur = cur.next  # @11
        return head  # @14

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

    def values(self, head) -> list[int]:  # @33
        ans = []  # @34
        while head is not None:  # @35 顺着 next 依次收集，走到 None 结束
            ans.append(head.val)  # @- 将新元素追加到 ans 末尾。
            head = head.next  # @- 当前表头已处理，从下一节点继续。
        return ans  # @36
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 48, '最多演示 48 个节点')
    for i in range(1, len(a)):
        data.check(a[i - 1] <= a[i], '链表必须非递减')
    return s.values(s.deleteDuplicates(s.list(a)))
