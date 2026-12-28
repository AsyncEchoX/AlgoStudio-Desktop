class Solution:  # @4 把解法和辅助方法放在同一类中。
    def sortList(self, head):  # @5
        nodes = []  # @6
        p = head  # @- 从头节点开始沿 next 遍历。
        while p is not None:  # @7
            nodes.append(p)  # @8
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        nodes.sort(key=lambda p: p.val)  # @10
        tail = None  # @11
        for i in range(len(nodes) - 1, -1, -1):  # @12
            p = nodes[i]  # @13
            p.next = tail  # @14
            tail = p  # @15
        return tail  # @17

    class ListNode:  # @20
        def __init__(self, v: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @22
            self.val = v  # @23 初始后继为 None

    def list(self, values: list[int]):  # @26
        head = None  # @27
        for i in range(len(values) - 1, -1, -1):  # @28
            node = Solution.ListNode(values[i])  # @29
            node.next = head  # @30
            head = node  # @31
        return head  # @33 返回新建链表的首节点，空表返回 None

    def values(self, head) -> list[int]:  # @36
        ans = []  # @37
        while head is not None:  # @38 顺着 next 依次收集，走到 None 结束
            ans.append(head.val)  # @- 将新元素追加到 ans 末尾。
            head = head.next  # @- 当前表头已处理，从下一节点继续。
        return ans  # @39
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 48, '链表最多演示 48 个节点')
    return s.values(s.sortList(s.list(a)))
