class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def removeElements(self, head, val):  # @10
        dummy = Solution.ListNode(0)  # @11
        dummy.next = head  # @12
        prev = dummy  # @13
        while prev.next:  # @14
            if prev.next.val == val:  # @15
                prev.next = prev.next.next  # @16
            else:  # @17
                prev = prev.next  # @18
        return dummy.next  # @21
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
    nodeOut = s.removeElements(head, val)
    valuesOut = []
    while nodeOut:
        data.check(len(valuesOut) < 512, "返回的链表存在环。")
        valuesOut.append(nodeOut.val)
        nodeOut = nodeOut.next
    return valuesOut
