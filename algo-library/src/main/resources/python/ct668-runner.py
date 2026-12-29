class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def removeDuplicateNodes(self,head):  # @10
        cur = head  # @11
        while cur:  # @12
            scan = cur  # @13
            while scan.next:  # @14
                if scan.next.val == cur.val:  # @15
                    scan.next = scan.next.next  # @16
                else:  # @17
                    scan = scan.next  # @18
            cur = cur.next  # @21
        return head  # @23
# %%
def solve(data, s):
    headValues = data.ints()
    data.check(len(headValues) <= 100, "链表最多 100 项。")
    head = None
    for headValue in reversed(headValues):
        headChild = Solution.ListNode(headValue)
        headChild.next = head
        head = headChild
    scanIn = head
    sizeIn = 0
    while scanIn is not None:
        sizeIn += 1
        data.check(sizeIn <= 40 and (0 <= scanIn.val and scanIn.val <= 20000), "链表至多 40 个节点，数值在 0 至 20000 之间。")
        scanIn = scanIn.next
    nodeOut = s.removeDuplicateNodes(head)
    valuesOut = []
    while nodeOut:
        data.check(len(valuesOut) < 512, "返回的链表存在环。")
        valuesOut.append(nodeOut.val)
        nodeOut = nodeOut.next
    return valuesOut
