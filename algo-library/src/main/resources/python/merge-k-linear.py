class Solution:  # @4 把解法和辅助方法放在同一类中。
    def mergeKLists(self, lists):  # @5
        head = None  # @6
        for i in range(len(lists)):  # @7
            head = self.merge(head, lists[i])  # @8
        return head  # @10

    def merge(self, a, b):  # @12
        dummy = Solution.ListNode(0)  # @13
        tail = dummy  # @14
        while a is not None and b is not None:  # @15
            if a.val <= b.val:  # @16
                tail.next = a  # @17
                a = a.next  # @18
            else:  # @19
                tail.next = b  # @20
                b = b.next  # @21
            tail = tail.next  # @23
        tail.next = b if a is None else a  # @25
        return dummy.next  # @26

    class ListNode:  # @29
        def __init__(self, v: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @31
            self.val = v  # @32 初始后继为 None

    def list(self, values: list[int]):  # @35
        head = None  # @36
        for i in range(len(values) - 1, -1, -1):  # @37
            node = Solution.ListNode(values[i])  # @38
            node.next = head  # @39
            head = node  # @40
        return head  # @42 返回新建链表的首节点，空表返回 None

    def values(self, head) -> list[int]:  # @45
        ans = []  # @46
        while head is not None:  # @47 顺着 next 依次收集，走到 None 结束
            ans.append(head.val)  # @- 将新元素追加到 ans 末尾。
            head = head.next  # @- 当前表头已处理，从下一节点继续。
        return ans  # @48
# %%
def solve(data, s):
    k = data.range(data.num(), 0, 10)
    size = 0
    heads = [None] * k
    for i in range(k):
        a = data.ints()
        size += len(a)
        data.check(size <= 40, '合计最多 40 项')
        for j in range(1, len(a)):
            data.check(a[j] >= a[j - 1], '每条输入链都要有序')
        heads[i] = s.list(a)
    return s.values(s.mergeKLists(heads))
