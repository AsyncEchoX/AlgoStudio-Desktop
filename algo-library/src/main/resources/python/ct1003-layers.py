class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numWays(self, n: int, relation: list[list[int]], k: int) -> int:  # @5
        m = len(relation)  # @6
        ways = [0] * (n)  # @7
        ways[0] = 1  # @8
        for t in range(0, k):  # @9
            nextCounts = [0] * (n)  # @10
            for e in range(0, m):  # @11
                a = relation[e][0]  # @12
                b = relation[e][1]  # @13
                nextCounts[b] += ways[a]  # @14
            ways = nextCounts  # @16
        return ways[n - 1]  # @18
# %%
def solve(data, s):
    n=data.range(data.num(),2,10)
    relation=data.grid()
    data.check(len(relation)>=0 and len(relation)<=20 and (len(relation)==0 or len(relation[0])==2),"数据尺寸无效。")
    for row in relation:
        for x in row: data.range(x,0,n-1)
    k=data.range(data.num(),1,5)
    return s.numWays(n,relation,k)
