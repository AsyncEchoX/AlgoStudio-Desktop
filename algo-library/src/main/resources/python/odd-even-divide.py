class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def sortOddEven(self, head: ListNode | None) -> ListNode | None:  # @10
        result = self.sortOddEvenRec(head)  # @11
        return result  # @12

    def sortOddEvenRec(self, head: ListNode | None) -> ListNode | None:  # @15
        if head is None or head.next is None:  # @16
            return head  # @17
        slow = head  # @19
        fast = head.next  # @20
        while fast is not None and fast.next is not None:  # @21
            slow = slow.next  # @22
            fast = fast.next.next  # @23
        right = slow.next  # @25
        slow.next = None  # @26
        a = self.sortOddEvenRec(head)  # @27
        b = self.sortOddEvenRec(right)  # @28
        dummy = Solution.ListNode(0)  # @29
        tail = dummy  # @30
        while a is not None and b is not None:  # @31
            if a.val < b.val:  # @32
                tail.next = a  # @33
                a = a.next  # @34
            else:  # @35
                tail.next = b  # @36
                b = b.next  # @37
            tail = tail.next  # @39
        tail.next = a if a is not None else b  # @41
        return dummy.next  # @42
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
