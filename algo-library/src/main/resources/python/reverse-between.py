class Solution:  # @4 把解法和辅助方法放在同一类中。
    def reverseBetween(self, head, left: int, right: int):  # @5
        dummy = Solution.ListNode(0)  # @6
        dummy.next = head  # @7
        pre = dummy  # @8
        for i in range(1, left):  # @9
            pre = pre.next  # @10
        tail = pre.next  # @12
        for i in range(left, right):  # @13
            move = tail.next  # @14
            tail.next = move.next  # @15
            move.next = pre.next  # @16
            pre.next = move  # @17
        return dummy.next  # @19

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
    p = data.ints()
    data.check(len(a) <= 48 and len(p) == 2 and p[0] >= 1 and p[0] <= p[1] and p[1] <= len(a), '要求 1 ≤ left ≤ right ≤ 节点数 ≤ 48')
    return s.values(s.reverseBetween(s.list(a), p[0], p[1]))
