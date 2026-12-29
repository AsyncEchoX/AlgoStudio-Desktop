from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minNumberOfSemesters(self, n: int, relations: list[list[int]], k: int) -> int:  # @5
        size = 1 << n  # @6
        need = [0] * (n)  # @7
        for p in relations:  # @8
            need[p[1] - 1] |= 1 << (p[0] - 1)  # @9
        dp = [0] * (size)  # @11
        dp = [n + 1] * size  # @12
        dp[0] = 0  # @13
        q = deque()  # @14
        q.append(0)  # @15
        while q:  # @16
            state = q.popleft()  # @17
            if state == size - 1:  # @18
                return dp[state]  # @19
            free = 0  # @21
            for i in range(0, n):  # @22
                if (state & (1 << i)) == 0 and (state & need[i]) == need[i]:  # @23
                    free |= 1 << i  # @24
            goal = min(k, free.bit_count())  # @27
            take = free  # @28
            while take > 0:  # @29
                count = take.bit_count()  # @30
                if count == goal:  # @31
                    dest = state | take  # @32
                    if dp[dest] > n:  # @33
                        dp[dest] = dp[state] + 1  # @34
                        q.append(dest)  # @35
                take = (take - 1) & free  # @38
        return -1  # @41
# %%
def solve(data, s):
    n=data.range(data.num(),1,6)
    e=data.grid()
    data.check(len(e)>=0 and len(e)<=18 and (len(e)==0 or len(e[0])==2),"数据尺寸无效。")
    for row in e:
        for x in row: data.range(x,1,n)
    k=data.range(data.num(),1,n)
    return s.minNumberOfSemesters(n,e,k)
