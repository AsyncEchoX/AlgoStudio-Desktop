class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def reversePrint(self,head):  # @10

        n = 0  # @12
        node = head  # @13
        while node:  # @14
            n += 1  # @15
            node = node.next  # @16
        out = [0]*n  # @18
        node = head  # @19
        while node:  # @20
            n -= 1  # @21
            out[n] = node.val  # @22
            node = node.next  # @23
        return out  # @25
# %%
def solve(data, s):
    headValues = data.ints()
    data.check(len(headValues) <= 100, "链表最多 100 项。")
    head = None
    for headValue in reversed(headValues):
        headChild = Solution.ListNode(headValue)
        headChild.next = head
        head = headChild
    return s.reversePrint(head)
