class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def getDecimalValue(self,head):  # @10
        value = 0  # @11
        cur = head  # @12
        while cur:  # @13
            value *= 2  # @14
            value += cur.val  # @15
            cur = cur.next  # @16
        return value  # @18
# %%
def solve(data, s):
    headValues = data.ints()
    data.check(1<=len(headValues)<=30, "链表长度为 1 至 30。")
    head = None
    for headValue in reversed(headValues):
        headChild = Solution.ListNode(headValue)
        headChild.next = head
        head = headChild
    for x in headValues:
        data.range(x,0,1)
    return s.getDecimalValue(head)
