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
        size = 0  # @16
        cur = head  # @17
        while cur is not None:  # @18
            size += 1  # @19
            cur = cur.next  # @20
        cursor = [head]  # @22
        root = self.build(cursor, size)  # @23
        return root  # @24

    def build(self, cursor: list[ListNode | None], size: int) -> TreeNode | None:  # @27
        if size == 0:  # @28
            return None  # @29
        leftSize = size // 2  # @31
        left = self.build(cursor, leftSize)  # @32
        current = cursor[0]  # @33
        root = Solution.TreeNode(current.val)  # @34
        root.left = left  # @35
        cursor[0] = current.next  # @36
        root.right = self.build(cursor, size - leftSize - 1)  # @37
        return root  # @38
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
