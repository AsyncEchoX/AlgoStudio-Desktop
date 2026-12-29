class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def deleteNode(self, head, val):  # @10
        result = self.visit(head, val)  # @11
        return result  # @12

    def visit(self, node, val):  # @15
        if not node:  # @16
            return None  # @17
        if node.val == val:  # @19
            return node.next  # @20
        node.next = self.visit(node.next, val)  # @22
        return node  # @23
# %%
def solve(data, s):
    headValues = data.ints()
    data.check(len(headValues) <= 100, "链表最多 100 项。")
    head = None
    for headValue in reversed(headValues):
        headChild = Solution.ListNode(headValue)
        headChild.next = head
        head = headChild
    data.check(len(headValues)<=40,"最多 40 项。")
    val=data.num()
    data.check(len(set(headValues))==len(headValues),"节点值须互异。")
    nodeOut = s.deleteNode(head, val)
    valuesOut = []
    while nodeOut:
        data.check(len(valuesOut) < 512, "返回的链表存在环。")
        valuesOut.append(nodeOut.val)
        nodeOut = nodeOut.next
    return valuesOut
