import heapq  # @- 提供最小堆操作。


class Solution:  # @4 封装本题解法。
    def simulate(self,n,ops):  # @5
        stacks = []  # @6
        out = []  # @7
        free = []  # @8
        right = -1  # @9
        for p in ops:  # @10
            if p[0]==1:  # @11
                i = heapq.heappop(free) if free else len(stacks)  # @12
                if i==len(stacks):  # @13
                    stacks.append([])  # @14
                stacks[i].append(p[1])  # @16
                if len(stacks[i])<n:  # @17
                    heapq.heappush(free,i)  # @18
                right=max(right,i)  # @20
            else:  # @21
                i = right if p[0]==0 else p[1]  # @22
                value = -1  # @23
                if 0<=i<len(stacks) and stacks[i]:  # @24
                    value = stacks[i].pop()  # @25
                    if len(stacks[i])==n-1:  # @26
                        heapq.heappush(free,i)  # @27
                while right>=0 and not stacks[right]:  # @30
                    right -= 1  # @31
                out.append(value)  # @33
        return out  # @36
# %%
def solve(data,s):
    n=data.range(data.num(),1,30)
    ops=data.grid()
    data.check(len(ops)<=60,"最多 60 条指令。")
    for p in ops:
        data.check(len(p)==2 and (p[0]==0 and p[1]==0 or p[0]==1 and p[1]>=1 and p[1]<=20000 or p[0]==2 and p[1]>=0 and p[1]<=100000),"操作参数无效。")
    return s.simulate(n,ops)
