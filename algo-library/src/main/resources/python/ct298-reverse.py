class Solution:  # @4 把解法和辅助方法放在同一类中。
    def reverseList(self, head):  # @5
        prev = None  # @6 反转后的尾节点应指向 None
        cur = head  # @7
        while cur is not None:  # @8
            next = cur.next  # @9
            cur.next = prev  # @10
            prev = cur  # @11
            cur = next  # @12
        return prev  # @14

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
    data.check(len(a) <= 48, '链表演示最多 48 个节点')
    return s.values(s.reverseList(s.list(a)))
