class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = self.prev = None  # @8
    def simulate(self,ops):  # @10
        head = self.ListNode(0)  # @11
        size = 0  # @12
        out = []  # @13
        tail = self.ListNode(0)  # @14
        head.next = tail  # @15
        tail.prev = head  # @16
        for p in ops:  # @17
            op = p[0]  # @18
            i = size if op==2 else p[1]  # @19
            if i>size or (i==size and (op==0 or op==4)):  # @20
                if op==0:  # @21
                    out.append(-1)  # @22
            else:  # @24
                prev = head  # @25
                if i <= size-i:  # @26
                    for k in range(i):  # @27
                        prev = prev.next  # @28
                else:  # @30
                    prev = tail  # @31
                    for k in range(size,i-1,-1):  # @32
                        prev = prev.prev  # @33
                if op==0:  # @36
                    out.append(prev.next.val)  # @37
                elif op==4:  # @38
                    prev.next = prev.next.next  # @39
                    prev.next.prev = prev  # @40
                    size -= 1  # @41
                else:  # @42
                    node = self.ListNode(p[2])  # @43
                    node.next = prev.next  # @44
                    node.prev = prev  # @45
                    node.next.prev = node  # @46
                    prev.next = node  # @47
                    size += 1  # @48
        return out  # @52
# %%
def solve(data,s):
    ops=data.grid()
    data.check(len(ops)<=60,"最多 60 条指令。")
    for p in ops:
        data.check(len(p)==3 and ((p[0]==0 or p[0]==4) and p[2]==0 or (p[0]==1 or p[0]==2) and p[1]==0 or p[0]==3) and p[1]>=0 and p[1]<=1000 and p[2]>=0 and p[2]<=1000,"操作参数无效。")
    return s.simulate(ops)
