class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:  # @10
        if head is None:  # @11
            return None  # @12
        nodes = []  # @14
        cur = head  # @15
        while cur is not None:  # @16
            nodes.append(cur)  # @17
            cur = cur.next  # @18
        dummy = Solution.ListNode(0)  # @20
        tail = dummy  # @21
        for start in range(2):  # @22
            for i in range(start, len(nodes), 2):  # @23
                tail.next = nodes[i]  # @24
                tail = tail.next  # @25
        tail.next = None  # @28
        return dummy.next  # @29
# %%
def solve(data, s):
    headValues = data.ints()
    data.check(len(headValues) <= 100, "链表最多 100 项。")
    head = None
    for headValue in reversed(headValues):
        headChild = Solution.ListNode(headValue)
        headChild.next = head
        head = headChild
    nodeOut = s.oddEvenList(head)
    valuesOut = []
    while nodeOut:
        data.check(len(valuesOut) < 512, "返回的链表存在环。")
        valuesOut.append(nodeOut.val)
        nodeOut = nodeOut.next
    return valuesOut
