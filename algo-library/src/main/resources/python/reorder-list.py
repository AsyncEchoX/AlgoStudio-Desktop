class Solution:  # @4 把解法和辅助方法放在同一类中。
    def reorderList(self, head) -> None:  # @5
        if head is None or head.next is None:  # @6
            return  # @7
        slow = head  # @9
        fast = head  # @10
        while fast.next is not None and fast.next.next is not None:  # @11
            slow = slow.next  # @12
            fast = fast.next.next  # @13
        cur = slow.next  # @15
        slow.next = None  # @16
        back = None  # @17
        while cur is not None:  # @18
            next = cur.next  # @19
            cur.next = back  # @20
            back = cur  # @21
            cur = next  # @22
        front = head  # @24
        while back is not None:  # @25
            a = front.next  # @26
            b = back.next  # @27
            front.next = back  # @28
            back.next = a  # @29
            front = a  # @30
            back = b  # @31
        return  # @33

    class ListNode:  # @36
        def __init__(self, v: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @38
            self.val = v  # @39 初始后继为 None

    def list(self, values: list[int]):  # @42
        head = None  # @43
        for i in range(len(values) - 1, -1, -1):  # @44
            node = Solution.ListNode(values[i])  # @45
            node.next = head  # @46
            head = node  # @47
        return head  # @49 返回新建链表的首节点，空表返回 None

    def values(self, head) -> list[int]:  # @52
        ans = []  # @53
        while head is not None:  # @54 顺着 next 依次收集，走到 None 结束
            ans.append(head.val)  # @- 将新元素追加到 ans 末尾。
            head = head.next  # @- 当前表头已处理，从下一节点继续。
        return ans  # @55
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 48, '最多演示 48 个节点')
    head = s.list(a)
    s.reorderList(head)
    return s.values(head)
