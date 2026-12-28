class Solution:  # @4 把解法和辅助方法放在同一类中。
    def isPalindrome(self, head) -> bool:  # @5
        values = []  # @6
        p = head  # @- 从头节点开始沿 next 遍历。
        while p is not None:  # @7
            values.append(p.val)  # @8
            p = p.next  # @- 沿 next 前进一格，继续检查后继节点。
        l, r = 0, len(values) - 1  # @10
        while l < r:  # @11
            a, b = values[l], values[r]  # @12
            if a != b:  # @13
                return False  # @14
            l += 1  # @16
            r -= 1  # @17
        return True  # @19

    class ListNode:  # @22
        def __init__(self, v: int):  # @- 初始化当前实例的独立状态。
            self.next = None  # @24
            self.val = v  # @25 初始后继为 None

    def list(self, values: list[int]):  # @28
        head = None  # @29
        for i in range(len(values) - 1, -1, -1):  # @30
            node = Solution.ListNode(values[i])  # @31
            node.next = head  # @32
            head = node  # @33
        return head  # @35 返回新建链表的首节点，空表返回 None

    def values(self, head) -> list[int]:  # @38
        ans = []  # @39
        while head is not None:  # @40 顺着 next 依次收集，走到 None 结束
            ans.append(head.val)  # @- 将新元素追加到 ans 末尾。
            head = head.next  # @- 当前表头已处理，从下一节点继续。
        return ans  # @41
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 48, '链表最多演示 48 个节点')
    return s.isPalindrome(s.list(a))
