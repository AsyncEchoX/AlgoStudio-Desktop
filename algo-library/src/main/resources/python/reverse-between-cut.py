class Solution:  # @4 把解法和辅助方法放在同一类中。
    def reverseBetween(self, head, left: int, right: int):  # @5
        dummy = Solution.ListNode(0)  # @6
        dummy.next = head  # @7
        before = dummy  # @8
        for i in range(1, left):  # @9
            before = before.next  # @10
        start = before.next  # @12
        p = start  # @- 把右侧计算结果保存到 p。
        prev = None  # @13
        for i in range(left, right + 1):  # @14
            next = p.next  # @15
            p.next = prev  # @16
            prev = p  # @17
            p = next  # @18
        start.next = p  # @20
        before.next = prev  # @21
        return dummy.next  # @22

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
    p = data.ints()
    data.check(len(a) <= 48 and len(p) == 2 and p[0] >= 1 and p[0] <= p[1] and p[1] <= len(a), '要求 1 ≤ left ≤ right ≤ 节点数 ≤ 48')
    return s.values(s.reverseBetween(s.list(a), p[0], p[1]))
