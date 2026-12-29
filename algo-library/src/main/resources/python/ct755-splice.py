class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = self.prev = self.child = None  # @8
    def flatten(self,head):  # @10
        if not head:  # @11
            return None  # @12
        cur = head  # @14
        while cur:  # @15
            if cur.child:  # @16
                tail = cur.child  # @17
                while tail.next:  # @18
                    tail = tail.next  # @19
                tail.next = cur.next  # @21
                if tail.next:  # @22
                    tail.next.prev = tail  # @23
                cur.next = cur.child  # @25
                cur.next.prev = cur  # @26
                cur.child = None  # @27
            cur = cur.next  # @29
        return head  # @31
# %%
def solve(data,s):
    a=data.grid()
    data.check(len(a)<=30,"至多 30 个节点。")
    nodes=[]
    tails={}
    for i,v in enumerate(a):
        data.check(len(v)==2 and -1<=v[1]<i,"每项为数值和先前父节点下标，顶层用 -1。")
        x=s.ListNode(v[0])
        nodes.append(x)
        group=v[1]
        x.prev=tails.get(group)
        if x.prev:
            x.prev.next=x
        elif group>=0:
            nodes[group].child=x
        tails[group]=x
    cur=s.flatten(nodes[0] if nodes else None)
    prev=None
    unseen=set(nodes)
    out=[]
    while cur:
        data.check(cur in unseen and cur.prev is prev and cur.child is None,"原节点、前驱或子链未正确修复。")
        unseen.remove(cur)
        out.append(cur.val)
        prev,cur=cur,cur.next
    data.check(not unseen,"丢失原节点。")
    return out
