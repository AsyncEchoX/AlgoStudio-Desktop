class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:  # @10
        if head is None:  # @11
            return None  # @12
        odd = head  # @14
        even = head.next  # @15
        firstEven = even  # @16
        while even is not None and even.next is not None:  # @17
            odd.next = even.next  # @18
            odd = odd.next  # @19
            even.next = odd.next  # @20
            even = even.next  # @21
        odd.next = firstEven  # @23
        return head  # @24
# %%
def solve(data, s):
    headValues = data.ints()
    data.check(len(headValues) <= 100, "链表最多 100 项。")
    head = None
    for headValue in reversed(headValues):
        headChild = Solution.ListNode(headValue)
        headChild.next = head
        head = headChild
    nodeOut = s.oddEvenList(head)
    valuesOut = []
    while nodeOut:
        data.check(len(valuesOut) < 512, "返回的链表存在环。")
        valuesOut.append(nodeOut.val)
        nodeOut = nodeOut.next
    return valuesOut
