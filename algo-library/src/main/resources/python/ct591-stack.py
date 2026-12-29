class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def nextLargerNodes(self, head):  # @10
        out = []  # @11
        cur = head  # @12
        seen = []  # @13
        stack = []  # @14
        while cur:  # @15
            x = cur.val  # @16
            while stack and seen[stack[-1]] < x:  # @17
                i = stack.pop()  # @18
                out[i] = x  # @19
            stack.append(len(seen))  # @21
            seen.append(x)  # @22
            out.append(0)  # @23
            cur = cur.next  # @24
        return out  # @26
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
    for x in headValues:
        data.range(x,1,1000000000)
    return s.nextLargerNodes(head)
