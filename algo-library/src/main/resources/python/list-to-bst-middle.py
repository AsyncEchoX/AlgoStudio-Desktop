from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    class TreeNode:  # @10
        def __init__(self, val: int):  # @11
            self.val = val  # @12
            self.left = None  # @13
            self.right = None  # @- 另一个方向也从空连接开始。
    def sortedListToBST(self, head: ListNode | None) -> TreeNode | None:  # @15
        root = self.fromRange(head, None)  # @16
        return root  # @17

    def fromRange(self, first: ListNode | None, end: ListNode | None) -> TreeNode | None:  # @20
        if first == end:  # @21
            return None  # @22
        slow = first  # @24
        fast = first  # @25
        while fast != end and fast.next != end:  # @26
            slow = slow.next  # @27
            fast = fast.next.next  # @28
        root = Solution.TreeNode(slow.val)  # @30
        root.left = self.fromRange(first, slow)  # @31
        root.right = self.fromRange(slow.next, end)  # @32
        return root  # @33
# %%
def solve(data, s):
    headValues = data.ints()
    data.check(len(headValues) <= 100, "链表最多 100 项。")
    head = None
    for headValue in reversed(headValues):
        headChild = Solution.ListNode(headValue)
        headChild.next = head
        head = headChild
    curIn = head
    while curIn is not None and curIn.next is not None:
        data.check(curIn.val < curIn.next.val, "链表值必须严格递增。")
        curIn = curIn.next
    result = []
    level = deque([s.sortedListToBST(head)])
    while level:
        node = level.popleft()
        if not node:
            result.append("null")
        else:
            data.check(len(result) <= 512, "返回的结构不是树。")
            result.append(str(node.val))
            level.extend((node.left, node.right))
    while result and result[-1] == "null":
        result.pop()
    return result
