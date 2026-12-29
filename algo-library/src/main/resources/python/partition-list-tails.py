class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:  # @10
        small = Solution.ListNode(0)  # @11
        large = Solution.ListNode(0)  # @12
        low = small  # @13
        high = large  # @14
        while head is not None:  # @15
            nxt = head.next  # @16
            head.next = None  # @17
            if head.val < x:  # @18
                low.next = head  # @19
                low = head  # @20
            else:  # @21
                high.next = head  # @22
                high = head  # @23
            head = nxt  # @25
        low.next = large.next  # @27
        return small.next  # @28
# %%
def solve(data, s):
    headValues = data.ints()
    data.check(len(headValues) <= 100, "链表最多 100 项。")
    head = None
    for headValue in reversed(headValues):
        headChild = Solution.ListNode(headValue)
        headChild.next = head
        head = headChild
    x = data.num()
    nodeOut = s.partition(head, x)
    valuesOut = []
    while nodeOut:
        data.check(len(valuesOut) < 512, "返回的链表存在环。")
        valuesOut.append(nodeOut.val)
        nodeOut = nodeOut.next
    return valuesOut
