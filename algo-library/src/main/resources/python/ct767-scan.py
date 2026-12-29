class Solution:  # @4 封装本题解法。
    def simulate(self,n,ops):  # @5
        stacks = []  # @6
        out = []  # @7
        for p in ops:  # @8
            if p[0]==1:  # @9
                i = 0  # @10
                while i<len(stacks) and len(stacks[i])==n:  # @11
                    i += 1  # @12
                if i==len(stacks):  # @14
                    stacks.append([])  # @15
                stacks[i].append(p[1])  # @17
            else:  # @18
                right=len(stacks)-1  # @19
                if p[0]==0:  # @20
                    while right>=0 and not stacks[right]:  # @21
                        right -= 1  # @22
                i = right if p[0]==0 else p[1]  # @25
                value = -1  # @26
                if 0<=i<len(stacks) and stacks[i]:  # @27
                    value = stacks[i].pop()  # @28
                out.append(value)  # @30
        return out  # @33
# %%
def solve(data,s):
    n=data.range(data.num(),1,30)
    ops=data.grid()
    data.check(len(ops)<=60,"最多 60 条指令。")
    for p in ops:
        data.check(len(p)==2 and (p[0]==0 and p[1]==0 or p[0]==1 and p[1]>=1 and p[1]<=20000 or p[0]==2 and p[1]>=0 and p[1]<=100000),"操作参数无效。")
    return s.simulate(n,ops)
