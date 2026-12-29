class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def nextLargerNodes(self, head):  # @10
        out = []  # @11
        cur = head  # @12
        while cur:  # @13
            scan = cur.next  # @14
            while scan and scan.val <= cur.val:  # @15
                scan = scan.next  # @16
            out.append(scan.val if scan else 0)  # @18
            cur = cur.next  # @19
        return out  # @21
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
