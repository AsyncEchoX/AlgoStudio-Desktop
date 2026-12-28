from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def reverseBetween(self, head, left: int, right: int):  # @5
        dummy = Solution.ListNode(0)  # @6
        dummy.next = head  # @7
        tail = dummy  # @8
        for i in range(1, left):  # @9
            tail = tail.next  # @10
        st = deque()  # @12
        p = tail.next  # @13
        for i in range(left, right + 1):  # @14
            st.append(p)  # @15
            p = p.next  # @16
        while st:  # @18
            node = st.pop()  # @19
            node.next = None  # @20
            tail.next = node  # @21
            tail = node  # @22
        tail.next = p  # @24
        return dummy.next  # @25

    class ListNode:  # @28
        def __init__(self, v: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @30
            self.val = v  # @31 初始后继为 None

    def list(self, values: list[int]):  # @34
        head = None  # @35
        for i in range(len(values) - 1, -1, -1):  # @36
            node = Solution.ListNode(values[i])  # @37
            node.next = head  # @38
            head = node  # @39
        return head  # @41 返回新建链表的首节点，空表返回 None

    def values(self, head) -> list[int]:  # @44
        ans = []  # @45
        while head is not None:  # @46 顺着 next 依次收集，走到 None 结束
            ans.append(head.val)  # @- 将新元素追加到 ans 末尾。
            head = head.next  # @- 当前表头已处理，从下一节点继续。
        return ans  # @47
# %%
def solve(data, s):
    a = data.ints()
    p = data.ints()
    data.check(len(a) <= 48 and len(p) == 2 and p[0] >= 1 and p[0] <= p[1] and p[1] <= len(a), '要求 1 ≤ left ≤ right ≤ 节点数 ≤ 48')
    return s.values(s.reverseBetween(s.list(a), p[0], p[1]))
