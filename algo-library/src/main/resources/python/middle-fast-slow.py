class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def middleNode(self, head: ListNode | None) -> ListNode | None:  # @10
        slow = head  # @11
        fast = head  # @12
        if head.next is None:  # @13
            return head  # @14
        while fast is not None and fast.next is not None:  # @16
            slow = slow.next  # @17
            fast = fast.next.next  # @18
        return slow  # @20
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
