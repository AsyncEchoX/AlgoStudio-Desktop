class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def addTwoNumbers(self, a: ListNode | None, b: ListNode | None) -> ListNode | None:  # @10
        first = self.reverseList(a)  # @11
        second = self.reverseList(b)  # @12
        x = first  # @13
        y = second  # @14
        head = None  # @15
        carry = 0  # @16
        while x is not None or y is not None or carry > 0:  # @17
            total = carry  # @18
            if x is not None:  # @19
                total += x.val  # @20
                x = x.next  # @21
            if y is not None:  # @23
                total += y.val  # @24
                y = y.next  # @25
            node = Solution.ListNode(total % 10)  # @27
            node.next = head  # @28
            head = node  # @29
            carry = total // 10  # @30
        a = self.reverseList(first)  # @32
        b = self.reverseList(second)  # @33
        return head  # @34

    def reverseList(self, head: ListNode | None) -> ListNode | None:  # @37
        prev = None  # @38
        while head is not None:  # @39
            following = head.next  # @40
            head.next = prev  # @41
            prev = head  # @42
            head = following  # @43
        return prev  # @45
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
