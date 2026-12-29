class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    class ListNode:  # @5
        def __init__(self, val: int):  # @6
            self.val = val  # @7
            self.next = None  # @8
    def simulate(self,ops):  # @10
        head = self.ListNode(0)  # @11
        size = 0  # @12
        out = []  # @13
        for p in ops:  # @14
            op = p[0]  # @15
            i = size if op==2 else p[1]  # @16
            if i>size or (i==size and (op==0 or op==4)):  # @17
                if op==0:  # @18
                    out.append(-1)  # @19
            else:  # @21
                prev = head  # @22
                for k in range(i):  # @23
                    prev = prev.next  # @24
                if op==0:  # @26
                    out.append(prev.next.val)  # @27
                elif op==4:  # @28
                    prev.next = prev.next.next  # @29
                    size -= 1  # @30
                else:  # @31
                    node = self.ListNode(p[2])  # @32
                    node.next = prev.next  # @33
                    prev.next = node  # @34
                    size += 1  # @35
        return out  # @39
# %%
def solve(data,s):
    ops=data.grid()
    data.check(len(ops)<=60,"最多 60 条指令。")
    for p in ops:
        data.check(len(p)==3 and ((p[0]==0 or p[0]==4) and p[2]==0 or (p[0]==1 or p[0]==2) and p[1]==0 or p[0]==3) and p[1]>=0 and p[1]<=1000 and p[2]>=0 and p[2]<=1000,"操作参数无效。")
    return s.simulate(ops)
