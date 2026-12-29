class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def addTwoNumbers(self, a: ListNode | None, b: ListNode | None) -> ListNode | None:  # @10
        leftStack = []  # @11
        rightStack = []  # @12
        while a is not None:  # @13
            leftStack.append(a.val)  # @14
            a = a.next  # @15
        while b is not None:  # @17
            rightStack.append(b.val)  # @18
            b = b.next  # @19
        carry = 0  # @21
        head = None  # @22
        while len(leftStack) > 0 or len(rightStack) > 0 or carry > 0:  # @23
            total = carry  # @24
            if len(leftStack) > 0:  # @25
                total += leftStack[-1]  # @26
                leftStack.pop()  # @27
            if len(rightStack) > 0:  # @29
                total += rightStack[-1]  # @30
                rightStack.pop()  # @31
            node = Solution.ListNode(total % 10)  # @33
            node.next = head  # @34
            head = node  # @35
            carry = total // 10  # @36
        return head  # @38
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
