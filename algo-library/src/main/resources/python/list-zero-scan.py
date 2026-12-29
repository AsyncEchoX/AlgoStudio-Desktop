class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def removeZeroSumSublists(self, head: ListNode | None) -> ListNode | None:  # @10
        dummy = Solution.ListNode(0)  # @11
        dummy.next = head  # @12
        prev = dummy  # @13
        while prev is not None:  # @14
            total = 0  # @15
            end = prev  # @16
            scan = prev.next  # @17
            while scan is not None:  # @18
                total += scan.val  # @19
                if total == 0:  # @20
                    end = scan  # @21
                scan = scan.next  # @23
            prev.next = end.next  # @25
            prev = prev.next  # @26
        return dummy.next  # @28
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
        data.check(sizeIn <= 40 and (-1000000 <= scanIn.val and scanIn.val <= 1000000), "链表至多 40 个节点，数值绝对值不超过一百万。")
        scanIn = scanIn.next
    nodeOut = s.removeZeroSumSublists(head)
    valuesOut = []
    while nodeOut:
        data.check(len(valuesOut) < 512, "返回的链表存在环。")
        valuesOut.append(nodeOut.val)
        nodeOut = nodeOut.next
    return valuesOut
