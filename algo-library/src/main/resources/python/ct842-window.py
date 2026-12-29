from collections import deque  # @- 导入双端队列。


class Solution:  # @4 封装本题解法。
    def simulate(self,ops):  # @5
        out = []  # @6
        q = deque()  # @7
        counts = {}  # @8
        total = 0  # @9
        for op in ops:  # @10
            now = abs(op)  # @11
            while q and q[0]<=now-300:  # @12
                expired = q.popleft()  # @13
                total -= counts.pop(expired)  # @14
            if op>0:  # @16
                if now not in counts:  # @17
                    q.append(now)  # @18
                counts[now] = counts.get(now,0)+1  # @20
                total += 1  # @21
            else:  # @22
                out.append(total)  # @23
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
