from collections import deque  # @- 双端队列 deque 的两端都支持常数时间的插入与删除。


class Solution:  # @4 把解法和辅助方法放在同一类中。
    def reverseList(self, head):  # @5
        st = deque()  # @6
        dummy = Solution.ListNode(0)  # @7
        p = head  # @- 从头节点开始沿 next 遍历。
        while p is not None:  # @8
            st.append(p)  # @9
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        tail = dummy  # @11
        while st:  # @12
            p = st.pop()  # @13
            p.next = None  # @14
            tail.next = p  # @15
            tail = p  # @16
        return dummy.next  # @18

    class ListNode:  # @21
        def __init__(self, v: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @23
            self.val = v  # @24 初始后继为 None

    def list(self, values: list[int]):  # @27
        head = None  # @28
        for i in range(len(values) - 1, -1, -1):  # @29
            node = Solution.ListNode(values[i])  # @30
            node.next = head  # @31
            head = node  # @32
        return head  # @34 返回新建链表的首节点，空表返回 None

    def values(self, head) -> list[int]:  # @37
        ans = []  # @38
        while head is not None:  # @39 顺着 next 依次收集，走到 None 结束
            ans.append(head.val)  # @- 将新元素追加到 ans 末尾。
            head = head.next  # @- 当前表头已处理，从下一节点继续。
        return ans  # @40
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 48, '链表演示最多 48 个节点')
    return s.values(s.reverseList(s.list(a)))
