class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = self.prev = None  # @8
    def reverseList(self,head):  # @10
        tail = head  # @11
        while tail and tail.next:  # @12
            move = tail.next  # @13
            tail.next = move.next  # @14
            if tail.next:  # @15
                tail.next.prev = tail  # @16
            move.prev = None  # @18
            move.next = head  # @19
            head.prev = move  # @20
            head = move  # @21
        return head  # @23
# %%
def solve(data,s):
    a=data.ints()
    data.check(len(a)<=40,"至多 40 个节点。")
    nodes=[s.ListNode(x) for x in a]
    for left,right in zip(nodes,nodes[1:]):
        left.next=right
        right.prev=left
    cur=s.reverseList(nodes[0] if nodes else None)
    out=[]
    while cur:
        k=len(out)
        data.check(k<len(nodes) and cur is nodes[-1-k] and cur.prev is (nodes[-k] if k else None),"反转后双向链接不正确。")
        out.append(cur.val)
        cur=cur.next
    data.check(len(out)==len(nodes),"缺少节点。")
    return out
