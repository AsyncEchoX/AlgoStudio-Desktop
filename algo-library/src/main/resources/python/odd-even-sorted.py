class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def sortOddEven(self, head: ListNode | None) -> ListNode | None:  # @10
        odd = Solution.ListNode(0)  # @11
        tail = odd  # @12
        even = None  # @13
        isOdd = True  # @14
        while head is not None:  # @15
            following = head.next  # @16
            if isOdd:  # @17
                tail.next = head  # @18
                tail = head  # @19
                tail.next = None  # @20
            else:  # @21
                head.next = even  # @22
                even = head  # @23
            isOdd = not isOdd  # @25
            head = following  # @26
        first = odd.next  # @28
        tail = odd  # @29
        while first is not None and even is not None:  # @30
            if first.val <= even.val:  # @31
                tail.next = first  # @32
                first = first.next  # @33
            else:  # @34
                tail.next = even  # @35
                even = even.next  # @36
            tail = tail.next  # @38
        tail.next = first if first is not None else even  # @40
        return odd.next  # @41
# %%
def solve(data, s):
    headValues = data.ints()
    data.check(len(headValues) <= 100, "链表最多 100 项。")
    head = None
    for headValue in reversed(headValues):
        headChild = Solution.ListNode(headValue)
        headChild.next = head
        head = headChild
    cur = head
    odd = True
    while cur is not None and cur.next is not None and cur.next.next is not None:
        data.check(cur.val <= cur.next.next.val if odd else cur.val >= cur.next.next.val, "请检查奇数位是否递增、偶数位是否递减。")
        odd = not odd
        cur = cur.next
    nodeOut = s.sortOddEven(head)
    valuesOut = []
    while nodeOut:
        data.check(len(valuesOut) < 512, "返回的链表存在环。")
        valuesOut.append(nodeOut.val)
        nodeOut = nodeOut.next
    return valuesOut
