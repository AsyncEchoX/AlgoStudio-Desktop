class Solution:  # @4 把解法和辅助方法放在同一类中。
    def __init__(self):  # @- 初始化当前实例的独立状态。
        self.left = None  # @5

    def isPalindrome(self, head) -> bool:  # @6
        self.left = head  # @7
        ok = self.match(head)  # @8
        return ok  # @9

    def match(self, right) -> bool:  # @11
        if right is None:  # @12
            return True  # @13
        if not self.match(right.next):  # @15
            return False  # @16
        if self.left.val != right.val:  # @18
            return False  # @19
        self.left = self.left.next  # @21
        return True  # @22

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
    data.check(len(a) <= 48, '链表最多演示 48 个节点')
    return s.isPalindrome(s.list(a))
