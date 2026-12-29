class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def plusOne(self, head: ListNode | None) -> ListNode | None:  # @10
        dummy = Solution.ListNode(0)  # @11
        dummy.next = head  # @12
        last = dummy  # @13
        cur = head  # @14
        while cur is not None:  # @15
            if cur.val != 9:  # @16
                last = cur  # @17
            cur = cur.next  # @19
        last.val = last.val + 1  # @21
        cur = last.next  # @22
        while cur is not None:  # @23
            cur.val = 0  # @24
            cur = cur.next  # @25
        return dummy if dummy.val == 1 else head  # @27
# %%
def solve(data, s):
    headValues = data.ints()
    data.check(len(headValues) <= 100, "链表最多 100 项。")
    head = None
    for headValue in reversed(headValues):
        headChild = Solution.ListNode(headValue)
        headChild.next = head
        head = headChild
    data.check(head is not None and (head.val != 0 or head.next is None), "需要非空链表且无多余前导零。")
    currentIn = head
    sizeIn = 0
    while currentIn is not None:
        sizeIn += 1
        data.check(sizeIn <= 48 and (0 <= currentIn.val and currentIn.val <= 9), "至多 48 个节点，节点值在 0 至 9 之间。")
        currentIn = currentIn.next
    nodeOut = s.plusOne(head)
    valuesOut = []
    while nodeOut:
        data.check(len(valuesOut) < 512, "返回的链表存在环。")
        valuesOut.append(nodeOut.val)
        nodeOut = nodeOut.next
    return valuesOut
