class Solution:  # @4 封装本题解法。
    def simulate(self,n,ops):  # @5
        data = [0]*n  # @6
        size = 0  # @7
        out = []  # @8
        add = [0]*n  # @9
        for p in ops:  # @10
            if p[0] == 1:  # @11
                if size < n:  # @12
                    data[size] = p[1]  # @13
                    size += 1  # @14
            elif p[0] == 0:  # @16
                value = -1  # @17
                if size > 0:  # @18
                    size -= 1  # @19
                    value = data[size]+add[size]  # @20
                    if size > 0:  # @21
                        add[size-1] += add[size]  # @22
                    add[size] = 0  # @24
                out.append(value)  # @26
            else:  # @27
                m = min(size,p[1])  # @28
                if m > 0:  # @29
                    add[m-1] += p[2]  # @30
        return out  # @34
# %%
def solve(data,s):
    n=data.range(data.num(),1,40)
    ops=data.grid()
    data.check(len(ops)<=60,"至多 60 条操作。")
    for p in ops:
        data.check(len(p)==3 and 0<=p[0]<=2 and 0<=p[1]<=1000 and 0<=p[2]<=100 and (p[0]!=0 or p[1]==0) and (p[0]==2 or p[2]==0) and (p[0]==0 or p[1]>0),"操作参数无效。")
    return s.simulate(n,ops)
