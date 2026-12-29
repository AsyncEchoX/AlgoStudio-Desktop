class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minNumberOfSemesters(self, n: int, relations: list[list[int]], k: int) -> int:  # @5
        size = 1 << n  # @6
        need = [0] * (n)  # @7
        for p in relations:  # @8
            need[p[1] - 1] |= 1 << (p[0] - 1)  # @9
        dp = [0] * (size)  # @11
        dp = [n + 1] * size  # @12
        dp[0] = 0  # @13
        for state in range(0, size):  # @14
            if dp[state] <= n:  # @15
                free = 0  # @16
                for i in range(0, n):  # @17
                    if (state & (1 << i)) == 0 and (state & need[i]) == need[i]:  # @18
                        free |= 1 << i  # @19
                take = free  # @22
                while take > 0:  # @23
                    count = take.bit_count()  # @24
                    if count <= k:  # @25
                        dest = state | take  # @26
                        dp[dest] = min(dp[dest], dp[state] + 1)  # @27
                    take = (take - 1) & free  # @29
        if dp[size - 1] <= n:  # @33
            return dp[size - 1]  # @34
        return -1  # @36
# %%
def solve(data, s):
    n=data.range(data.num(),1,6)
    e=data.grid()
    data.check(len(e)>=0 and len(e)<=18 and (len(e)==0 or len(e[0])==2),"数据尺寸无效。")
    for row in e:
        for x in row: data.range(x,1,n)
    k=data.range(data.num(),1,n)
    return s.minNumberOfSemesters(n,e,k)
