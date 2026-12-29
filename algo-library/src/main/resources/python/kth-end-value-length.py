class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def kthToLast(self, head: ListNode | None, k: int) -> int:  # @10
        length = 0  # @11
        cur = head  # @12
        while cur is not None:  # @13
            length += 1  # @14
            cur = cur.next  # @15
        index = length - k  # @17
        cur = head  # @18
        for i in range(index):  # @19
            cur = cur.next  # @20
        return cur.val  # @22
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
