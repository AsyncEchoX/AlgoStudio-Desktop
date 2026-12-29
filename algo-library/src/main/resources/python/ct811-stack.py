class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def reversePrint(self,head):  # @10

        stack = []  # @12
        while head:  # @13
            stack.append(head.val)  # @14
            head = head.next  # @15
        out = [0]*len(stack)  # @17
        i = 0  # @18
        while stack:  # @19
            out[i] = stack.pop()  # @20
            i += 1  # @21
        return out  # @23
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
