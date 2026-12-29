class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def mergeInBetween(self, head, a, b, other):  # @10
        prev = head  # @11
        for i in range(1, a):  # @12
            prev = prev.next  # @13
        after = prev.next  # @15
        for i in range(a, b + 1):  # @16
            after = after.next  # @17
        tail = other  # @19
        while tail.next:  # @20
            tail = tail.next  # @21
        tail.next = after  # @23
        prev.next = other  # @24
        return head  # @25
# %%
def solve(data, s):
    headValues = data.ints()
    data.check(len(headValues) <= 100, "链表最多 100 项。")
    head = None
    for headValue in reversed(headValues):
        headChild = Solution.ListNode(headValue)
        headChild.next = head
        head = headChild
    a, b = data.num(), data.num()

    otherValues = data.ints()
    data.check(len(otherValues) <= 100, "链表最多 100 项。")
    other = None
    for otherValue in reversed(otherValues):
        otherChild = Solution.ListNode(otherValue)
        otherChild.next = other
        other = otherChild
    data.check(1<=a<=b<len(headValues)-1 and other and len(headValues)+len(otherValues)<=40, "请保留首尾，第二条链非空，总长至多 40。")
    nodeOut = s.mergeInBetween(head, a, b, other)
    valuesOut = []
    while nodeOut:
        data.check(len(valuesOut) < 512, "返回的链表存在环。")
        valuesOut.append(nodeOut.val)
        nodeOut = nodeOut.next
    return valuesOut
