class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:  # @10
        dummy = Solution.ListNode(0)  # @11
        dummy.next = head  # @12
        boundary = dummy  # @13
        while boundary.next is not None and boundary.next.val < x:  # @14
            boundary = boundary.next  # @15
        prev = boundary.next  # @17
        if prev is None:  # @18
            return dummy.next  # @19
        while prev.next is not None:  # @21
            cur = prev.next  # @22
            if cur.val < x:  # @23
                prev.next = cur.next  # @24
                cur.next = boundary.next  # @25
                boundary.next = cur  # @26
                boundary = cur  # @27
            else:  # @28
                prev = cur  # @29
        return dummy.next  # @32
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
