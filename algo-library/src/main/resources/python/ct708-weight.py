class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def getDecimalValue(self,head):  # @10
        value = 0  # @11
        cur = head  # @12
        n = 0  # @13
        while cur:  # @14
            n += 1  # @15
            cur = cur.next  # @16
        weight = 1 << (n-1)  # @18
        cur = head  # @19
        while cur:  # @20
            value += cur.val*weight  # @21
            weight //= 2  # @22
            cur = cur.next  # @23
        return value  # @25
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
