class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def insertionSortList(self, head: ListNode | None) -> ListNode | None:  # @10
        dummy = Solution.ListNode(0)  # @11
        dummy.next = head  # @12
        tail = head  # @13
        while tail is not None and tail.next is not None:  # @14
            node = tail.next  # @15
            if tail.val <= node.val:  # @16
                tail = node  # @17
                continue  # @18
            prev = dummy  # @20
            while prev.next.val <= node.val:  # @21
                prev = prev.next  # @22
            tail.next = node.next  # @24
            node.next = prev.next  # @25
            prev.next = node  # @26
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
        scanIn = scanIn.next
    data.check(sizeIn <= 32, "插入排序演示至多 32 个节点。")
    nodeOut = s.insertionSortList(head)
    valuesOut = []
    while nodeOut:
        data.check(len(valuesOut) < 512, "返回的链表存在环。")
        valuesOut.append(nodeOut.val)
        nodeOut = nodeOut.next
    return valuesOut
