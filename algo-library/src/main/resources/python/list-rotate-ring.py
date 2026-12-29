class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:  # @10
        if head is None:  # @11
            return None  # @12
        n = 1  # @14
        tail = head  # @15
        while tail.next is not None:  # @16
            n += 1  # @17
            tail = tail.next  # @18
        k %= n  # @20
        if k == 0:  # @21
            return head  # @22
        tail.next = head  # @24
        end = head  # @25
        for i in range(n - k - 1):  # @26
            end = end.next  # @27
        result = end.next  # @29
        end.next = None  # @30
        return result  # @31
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
