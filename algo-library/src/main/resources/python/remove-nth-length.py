class Solution:  # @4 把解法和辅助方法放在同一类中。
    def removeNthFromEnd(self, head, n: int):  # @5
        dummy = Solution.ListNode(0)  # @6
        dummy.next = head  # @7
        length = 0  # @8
        cur = head  # @- 从表头开始处理链表。
        while cur is not None:  # @9
            length += 1  # @10
            cur = cur.next  # @- 当前节点处理完毕，转向它的后继。
        p = dummy  # @12
        for i in range(length - n):  # @13
            p = p.next  # @14
        victim = p.next  # @16
        p.next = victim.next  # @17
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
    data.check(len(a) <= 48, '链表最多演示 48 个节点')
    data.check(len(a) > 0, '删除前链表不能为空')
    n = data.range(data.num(), 1, len(a))
    return s.values(s.removeNthFromEnd(s.list(a), n))
