class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def insertionSortList(self, head: ListNode | None) -> ListNode | None:  # @10
        dummy = Solution.ListNode(0)  # @11
        cur = head  # @12
        while cur is not None:  # @13
            nxt = cur.next  # @14
            value = cur.val  # @15
            prev = dummy  # @16
            while prev.next is not None and prev.next.val <= value:  # @17
                prev = prev.next  # @18
            cur.next = prev.next  # @20
            prev.next = cur  # @21
            cur = nxt  # @22
        return dummy.next  # @24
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
