from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def reverseKGroup(self, head, k: int):  # @5
        dummy = Solution.ListNode(0)  # @6
        tail = dummy  # @7
        while head is not None:  # @8
            st = deque()  # @9
            p = head  # @10
            while p is not None and len(st) < k:  # @11
                st.append(p)  # @12
                p = p.next  # @13
            if len(st) < k:  # @15
                tail.next = head  # @16
                break  # @17
            while st:  # @19
                node = st.pop()  # @20
                node.next = None  # @21
                tail.next = node  # @22
                tail = node  # @23
            head = p  # @25
        return dummy.next  # @27

    class ListNode:  # @30
        def __init__(self, v: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @32
            self.val = v  # @33 初始后继为 None

    def list(self, values: list[int]):  # @36
        head = None  # @37
        for i in range(len(values) - 1, -1, -1):  # @38
            node = Solution.ListNode(values[i])  # @39
            node.next = head  # @40
            head = node  # @41
        return head  # @43 返回新建链表的首节点，空表返回 None

    def values(self, head) -> list[int]:  # @46
        ans = []  # @47
        while head is not None:  # @48 顺着 next 依次收集，走到 None 结束
            ans.append(head.val)  # @- 将新元素追加到 ans 末尾。
            head = head.next  # @- 当前表头已处理，从下一节点继续。
        return ans  # @49
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 48, '链表最多演示 48 个节点')
    data.check(len(a) > 0, '请至少输入一个节点')
    k = data.range(data.num(), 1, len(a))
    return s.values(s.reverseKGroup(s.list(a), k))
