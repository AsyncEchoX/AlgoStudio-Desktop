class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def deleteNode(self, node: ListNode | None) -> None:  # @10
        cur = node  # @11
        while cur.next is not None:  # @12
            value = cur.next.val  # @13
            cur.val = value  # @14
            if cur.next.next is None:  # @15
                cur.next = None  # @16
                break  # @17
            cur = cur.next  # @19
        return  # @21
# %%
def solve(data, s):
    raw=data.ints()
    targetIn=data.num()
    data.check(3<=len(raw)<=40,"输入链表长度为 3 至 40。")
    data.check(len(set(raw))==len(raw),"节点值应互不相同。")
    head=None
    node=None
    for valueIn in reversed(raw):
        nextIn=Solution.ListNode(valueIn)
        nextIn.next=head
        head=nextIn
        if head.val==targetIn:
            node=head
    data.check(node is not None and node is not head and node.next is not None,"只能删除链表中存在的非首非尾节点。")
    s.deleteNode(node)
    valuesOut=[]
    while head:
        valuesOut.append(head.val)
        head=head.next
    return valuesOut
