class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = self.prev = None  # @8
    def reverseList(self,head):  # @10
        cur = head  # @11
        result = None  # @12
        while cur:  # @13
            next = cur.next  # @14
            cur.next = cur.prev  # @15
            cur.prev = next  # @16
            result = cur  # @17
            cur = next  # @18
        return result  # @20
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
