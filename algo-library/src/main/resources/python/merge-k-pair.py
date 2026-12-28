class Solution:  # @4 把解法和辅助方法放在同一类中。
    def mergeKLists(self, lists):  # @5
        k = len(lists)  # @6
        width = 1  # @- 把右侧计算结果保存到 width。
        while width < k:  # @7
            i = 0  # @- 下标从第一项开始，空输入会直接跳过循环。
            while i + width < k:  # @8
                lists[i] = self.merge(lists[i], lists[i + width])  # @9
                i += 2 * width  # @- 更新 i，供下一步使用。
            width *= 2  # @- 每轮参与归并的原始链表数翻倍。
        return None if k == 0 else lists[0]  # @12

    def merge(self, a, b):  # @14
        dummy = Solution.ListNode(0)  # @15
        tail = dummy  # @16
        while a is not None and b is not None:  # @17
            if a.val <= b.val:  # @18
                tail.next = a  # @19
                a = a.next  # @20
            else:  # @21
                tail.next = b  # @22
                b = b.next  # @23
            tail = tail.next  # @25
        tail.next = b if a is None else a  # @27
        return dummy.next  # @28

    class ListNode:  # @31
        def __init__(self, v: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @33
            self.val = v  # @34 初始后继为 None

    def list(self, values: list[int]):  # @37
        head = None  # @38
        for i in range(len(values) - 1, -1, -1):  # @39
            node = Solution.ListNode(values[i])  # @40
            node.next = head  # @41
            head = node  # @42
        return head  # @44 返回新建链表的首节点，空表返回 None

    def values(self, head) -> list[int]:  # @47
        ans = []  # @48
        while head is not None:  # @49 顺着 next 依次收集，走到 None 结束
            ans.append(head.val)  # @- 将新元素追加到 ans 末尾。
            head = head.next  # @- 当前表头已处理，从下一节点继续。
        return ans  # @50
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
