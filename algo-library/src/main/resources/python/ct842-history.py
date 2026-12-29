class Solution:  # @4 封装本题解法。
    def simulate(self,ops):  # @5
        out = []  # @6
        log = []  # @7
        for op in ops:  # @8
            now = abs(op)  # @9
            if op>0:  # @10
                log.append(now)  # @11
            else:  # @12
                l = 0  # @13
                r = len(log)  # @14
                while l<r:  # @15
                    m = (l+r)//2  # @16
                    if log[m]<=now-300:  # @17
                        l = m+1  # @18
                    else:  # @19
                        r = m  # @20
                out.append(len(log)-l)  # @23
        return out  # @26
# %%
def solve(data,s):
    ops=data.ints()
    data.check(len(ops)<=60,"至多 60 条指令。")
    last=1
    for x in ops:
        data.range(x,-1000000000,1000000000)
        last=data.range(abs(x),last,1000000000)
    return s.simulate(ops)
