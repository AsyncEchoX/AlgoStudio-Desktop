class Solution:  # @4 把解法和辅助方法放在同一类中。
    def sortList(self, head):  # @5
        if head is None or head.next is None:  # @6
            return head  # @7
        slow, fast = head, head.next  # @9
        while fast is not None and fast.next is not None:  # @10
            slow = slow.next  # @11
            fast = fast.next.next  # @12
        right = slow.next  # @14
        slow.next = None  # @15
        a = self.sortList(head)  # @16
        b = self.sortList(right)  # @17
        first = self.merge(a, b)  # @18
        return first  # @19

    def merge(self, a, b):  # @21
        dummy = Solution.ListNode(0)  # @22
        tail = dummy  # @23
        while a is not None and b is not None:  # @24
            if a.val <= b.val:  # @25
                tail.next = a  # @26
                a = a.next  # @27
            else:  # @28
                tail.next = b  # @29
                b = b.next  # @30
            tail = tail.next  # @32
        tail.next = b if a is None else a  # @34
        return dummy.next  # @35

    class ListNode:  # @38
        def __init__(self, v: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @40
            self.val = v  # @41 初始后继为 None

    def list(self, values: list[int]):  # @44
        head = None  # @45
        for i in range(len(values) - 1, -1, -1):  # @46
            node = Solution.ListNode(values[i])  # @47
            node.next = head  # @48
            head = node  # @49
        return head  # @51 返回新建链表的首节点，空表返回 None

    def values(self, head) -> list[int]:  # @54
        ans = []  # @55
        while head is not None:  # @56 顺着 next 依次收集，走到 None 结束
            ans.append(head.val)  # @- 将新元素追加到 ans 末尾。
            head = head.next  # @- 当前表头已处理，从下一节点继续。
        return ans  # @57
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 48, '链表最多演示 48 个节点')
    return s.values(s.sortList(s.list(a)))
