class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def middleNode(self, head: ListNode | None) -> ListNode | None:  # @10
        n = 0  # @11
        cur = head  # @12
        while cur is not None:  # @13
            n += 1  # @14
            cur = cur.next  # @15
        cur = head  # @17
        for i in range(n // 2):  # @18
            cur = cur.next  # @19
        return cur  # @21
# %%
def solve(data, s):
    headValues = data.ints()
    data.check(len(headValues) <= 100, "链表最多 100 项。")
    head = None
    for headValue in reversed(headValues):
        headChild = Solution.ListNode(headValue)
        headChild.next = head
        head = headChild
    data.check(head is not None, "输入链表不能为空。")
    nodeOut = s.middleNode(head)
    valuesOut = []
    while nodeOut:
        data.check(len(valuesOut) < 512, "返回的链表存在环。")
        valuesOut.append(nodeOut.val)
        nodeOut = nodeOut.next
    return valuesOut
