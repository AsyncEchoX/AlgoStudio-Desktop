class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def kthToLast(self, head: ListNode | None, k: int) -> int:  # @10
        fast = head  # @11
        slow = head  # @12
        for step in range(k):  # @13
            fast = fast.next  # @14
        while fast is not None:  # @16
            fast = fast.next  # @17
            slow = slow.next  # @18
        answer = slow.val  # @20
        return answer  # @21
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
    scanIn = head
    sizeIn = 0
    while scanIn is not None:
        sizeIn += 1
        scanIn = scanIn.next
    data.check(1 <= k and k <= sizeIn, "k 必须在 1 至链表长度之间。")
    return s.kthToLast(head, k)
