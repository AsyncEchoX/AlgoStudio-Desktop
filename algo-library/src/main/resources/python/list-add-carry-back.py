class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def plusOne(self, head: ListNode | None) -> ListNode | None:  # @10
        carry = self.increment(head)  # @11
        if carry > 0:  # @12
            front = Solution.ListNode(carry)  # @13
            front.next = head  # @14
            return front  # @15
        return head  # @17

    def increment(self, node: ListNode | None) -> int:  # @20
        if node is None:  # @21
            return 1  # @22
        carry = self.increment(node.next)  # @24
        total = node.val + carry  # @25
        node.val = total % 10  # @26
        return total // 10  # @27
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
