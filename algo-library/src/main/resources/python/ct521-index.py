class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def mergeInBetween(self, head, a, b, other):  # @10
        left = []  # @11
        right = []  # @12
        cur = head  # @13
        while cur:  # @- 只处理非空节点。
            left.append(cur)  # @14
            cur = cur.next  # @- 继续访问下一节点。
        cur = other  # @16
        while cur:  # @- 有节点时继续遍历。
            right.append(cur)  # @17
            cur = cur.next  # @- 前进到下一项。
        left[a - 1].next = right[0]  # @19
        right[-1].next = left[b + 1]  # @20
        return head  # @21
# %%
def solve(data, s):
    headValues = data.ints()
    data.check(len(headValues) <= 100, "链表最多 100 项。")
    head = None
    for headValue in reversed(headValues):
        headChild = Solution.ListNode(headValue)
        headChild.next = head
        head = headChild
    a, b = data.num(), data.num()

    otherValues = data.ints()
    data.check(len(otherValues) <= 100, "链表最多 100 项。")
    other = None
    for otherValue in reversed(otherValues):
        otherChild = Solution.ListNode(otherValue)
        otherChild.next = other
        other = otherChild
    data.check(1<=a<=b<len(headValues)-1 and other and len(headValues)+len(otherValues)<=40, "请保留首尾，第二条链非空，总长至多 40。")
    nodeOut = s.mergeInBetween(head, a, b, other)
    valuesOut = []
    while nodeOut:
        data.check(len(valuesOut) < 512, "返回的链表存在环。")
        valuesOut.append(nodeOut.val)
        nodeOut = nodeOut.next
    return valuesOut
