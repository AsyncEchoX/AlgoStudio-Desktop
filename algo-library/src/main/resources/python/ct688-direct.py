class Solution:  # @4 封装本题解法。
    def simulate(self,n,ops):  # @5
        data = [0]*n  # @6
        size = 0  # @7
        out = []  # @8
        for p in ops:  # @9
            if p[0] == 1:  # @10
                if size < n:  # @11
                    data[size] = p[1]  # @12
                    size += 1  # @13
            elif p[0] == 0:  # @15
                value = -1  # @16
                if size > 0:  # @17
                    size -= 1  # @18
                    value = data[size]  # @19
                out.append(value)  # @21
            else:  # @22
                m = min(size,p[1])  # @23
                for i in range(m):  # @24
                    data[i] += p[2]  # @25
        return out  # @29
# %%
def solve(data,s):
    n=data.range(data.num(),1,40)
    ops=data.grid()
    data.check(len(ops)<=60,"至多 60 条操作。")
    for p in ops:
        data.check(len(p)==3 and 0<=p[0]<=2 and 0<=p[1]<=1000 and 0<=p[2]<=100 and (p[0]!=0 or p[1]==0) and (p[0]==2 or p[2]==0) and (p[0]==0 or p[1]>0),"操作参数无效。")
    return s.simulate(n,ops)
