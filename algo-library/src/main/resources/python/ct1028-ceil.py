class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def splitListToParts(self,head,k):  # @10
        out=[None]*k  # @11
        left=0  # @12
        cur=head  # @13
        while cur:  # @14
            left+=1  # @15
            cur=cur.next  # @16
        for i in range(min(k,left)):  # @18
            groups=k-i  # @19
            take=(left+groups-1)//groups  # @20
            out[i]=head  # @21
            tail=head  # @22
            for j in range(1,take):  # @23
                tail=tail.next  # @24
            head=tail.next  # @26
            tail.next=None  # @27
            left-=take  # @28
        return out  # @30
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
