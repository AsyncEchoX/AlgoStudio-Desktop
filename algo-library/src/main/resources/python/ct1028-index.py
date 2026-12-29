class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def splitListToParts(self,head,k):  # @10
        out=[None]*k  # @11
        nodes=[]  # @12
        while head:  # @13
            nodes.append(head)  # @14
            head=head.next  # @15
        n=len(nodes)  # @17
        base=n//k  # @18
        extra=n%k  # @19
        for i in range(k):  # @20
            start=i*base+min(i,extra)  # @21
            end=(i+1)*base+min(i+1,extra)  # @22
            if start<end:  # @23
                out[i]=nodes[start]  # @24
                tail=nodes[end-1]  # @25
                tail.next=None  # @26
        return out  # @29
# %%
def solve(data, s):
    headValues = data.ints()
    data.check(len(headValues) <= 100, "链表最多 100 项。")
    head = None
    for headValue in reversed(headValues):
        headChild = Solution.ListNode(headValue)
        headChild.next = head
        head = headChild
    scanIn = head
    sizeIn = 0
    while scanIn is not None:
        sizeIn += 1
        data.check(sizeIn <= 40 and (-1000000 <= scanIn.val and scanIn.val <= 1000000), "链表至多 40 个节点，数值绝对值不超过一百万。")
        scanIn = scanIn.next
    k=data.range(data.num(),1,50)
    parts=s.splitListToParts(head,k)
    out=[]
    for h in parts:
        row=[]
        while h:
            data.check(len(row)<40,"输出链表有环。")
            row.append(h.val)
            h=h.next
        out.append(row)
    return out
