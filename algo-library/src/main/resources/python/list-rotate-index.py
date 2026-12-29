class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:  # @10
        nodes = []  # @11
        cur = head  # @12
        while cur is not None:  # @13
            nodes.append(cur)  # @14
            cur = cur.next  # @15
        n = len(nodes)  # @17
        if n == 0 or k % n == 0:  # @18
            return head  # @19
        pos = n - k % n  # @21
        nodes[pos - 1].next = None  # @22
        nodes[n - 1].next = head  # @23
        return nodes[pos]  # @24
# %%
def solve(data, s):
    headValues = data.ints()
    data.check(len(headValues) <= 100, "链表最多 100 项。")
    head = None
    for headValue in reversed(headValues):
        headChild = Solution.ListNode(headValue)
        headChild.next = head
        head = headChild
    k = data.num()
    data.check(k >= 0, "移动次数应为非负整数。")
    nodeOut = s.rotateRight(head, k)
    valuesOut = []
    while nodeOut:
        data.check(len(valuesOut) < 512, "返回的链表存在环。")
        valuesOut.append(nodeOut.val)
        nodeOut = nodeOut.next
    return valuesOut
