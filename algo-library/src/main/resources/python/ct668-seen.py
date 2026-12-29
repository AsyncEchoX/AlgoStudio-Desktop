class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def removeDuplicateNodes(self,head):  # @10
        cur = head  # @11
        seen = set()  # @12
        while cur:  # @13
            seen.add(cur.val)  # @14
            while cur.next and cur.next.val in seen:  # @15
                cur.next = cur.next.next  # @16
            cur = cur.next  # @18
        return head  # @20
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
