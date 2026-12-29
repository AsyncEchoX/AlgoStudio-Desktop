class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def addTwoNumbers(self, a: ListNode | None, b: ListNode | None) -> ListNode | None:  # @10
        m = self.length(a)  # @11
        n = self.length(b)  # @12
        dummy = Solution.ListNode(0)  # @13
        tail = dummy  # @14
        last = dummy  # @15
        while m > 0 or n > 0:  # @16
            total = 0  # @17
            width = max(m, n)  # @18
            if m == width:  # @19
                total += a.val  # @20
                a = a.next  # @21
                m -= 1  # @22
            if n == width:  # @24
                total += b.val  # @25
                b = b.next  # @26
                n -= 1  # @27
            if total >= 10:  # @29
                last.val += 1  # @30
                cur = last.next  # @31
                while cur is not None:  # @32
                    cur.val = 0  # @33
                    cur = cur.next  # @34
                total -= 10  # @36
            tail.next = Solution.ListNode(total)  # @38
            tail = tail.next  # @39
            if total != 9:  # @40
                last = tail  # @41
        return dummy if dummy.val != 0 else dummy.next  # @44

    def length(self, head: ListNode | None) -> int:  # @47
        n = 0  # @48
        while head is not None:  # @49
            head = head.next  # @50
            n += 1  # @51
        return n  # @53
# %%
def solve(data, s):
    aValues = data.ints()
    data.check(len(aValues) <= 100, "链表最多 100 项。")
    a = None
    for aValue in reversed(aValues):
        aChild = Solution.ListNode(aValue)
        aChild.next = a
        a = aChild
    bValues = data.ints()
    data.check(len(bValues) <= 100, "链表最多 100 项。")
    b = None
    for bValue in reversed(bValues):
        bChild = Solution.ListNode(bValue)
        bChild.next = b
        b = bChild
    data.check(a is not None and (a.val != 0 or a.next is None), "链表非空，除零以外不能有前导零。")
    checka = a
    while checka is not None:
        data.check(0 <= checka.val and checka.val <= 9, "节点值应为十进制数字。")
        checka = checka.next
    data.check(b is not None and (b.val != 0 or b.next is None), "链表非空，除零以外不能有前导零。")
    checkb = b
    while checkb is not None:
        data.check(0 <= checkb.val and checkb.val <= 9, "节点值应为十进制数字。")
        checkb = checkb.next
    nodeOut = s.addTwoNumbers(a, b)
    valuesOut = []
    while nodeOut:
        data.check(len(valuesOut) < 512, "返回的链表存在环。")
        valuesOut.append(nodeOut.val)
        nodeOut = nodeOut.next
    return valuesOut
