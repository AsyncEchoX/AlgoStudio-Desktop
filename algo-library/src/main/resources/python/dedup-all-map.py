class Solution:  # @4 把解法和辅助方法放在同一类中。
    def deleteDuplicates(self, head):  # @5
        freq = {}  # @6
        dummy = Solution.ListNode(0)  # @7
        dummy.next = head  # @8
        p = head  # @- 从头节点开始沿 next 遍历。
        while p is not None:  # @9
            freq[p.val] = freq.get(p.val, 0) + 1  # @10
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        before = dummy  # @12
        while before.next is not None:  # @13
            p = before.next  # @14
            if freq.get(p.val) > 1:  # @15
                before.next = p.next  # @16
            else:  # @17
                before = p  # @18
        return dummy.next  # @21

    class ListNode:  # @24
        def __init__(self, v: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @26
            self.val = v  # @27 初始后继为 None

    def list(self, values: list[int]):  # @30
        head = None  # @31
        for i in range(len(values) - 1, -1, -1):  # @32
            node = Solution.ListNode(values[i])  # @33
            node.next = head  # @34
            head = node  # @35
        return head  # @37 返回新建链表的首节点，空表返回 None

    def values(self, head) -> list[int]:  # @40
        ans = []  # @41
        while head is not None:  # @42 顺着 next 依次收集，走到 None 结束
            ans.append(head.val)  # @- 将新元素追加到 ans 末尾。
            head = head.next  # @- 当前表头已处理，从下一节点继续。
        return ans  # @43
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 48, '最多演示 48 个节点')
    for i in range(1, len(a)):
        data.check(a[i - 1] <= a[i], '链表必须非递减')
    return s.values(s.deleteDuplicates(s.list(a)))
