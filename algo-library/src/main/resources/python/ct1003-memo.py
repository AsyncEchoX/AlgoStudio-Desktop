class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numWays(self, n: int, relation: list[list[int]], k: int) -> int:  # @5
        m = len(relation)  # @6
        adj = []  # @7
        for i in range(0, n):  # @8
            adj.append([])  # @9
        for p in relation:  # @11
            adj[p[0]].append(p[1])  # @12
        states = (k + 1) * n  # @14
        ways = [0] * (states)  # @15
        done = [0] * (states)  # @16
        cursor = [0] * (states)  # @17
        stack = []  # @18
        stack.append(k * n)  # @19
        while stack:  # @20
            state = stack[-1]  # @21
            left = state // n  # @22
            u = state % n  # @23
            j = cursor[state]  # @24
            if left == 0:  # @25
                ways[state] = int(u == n - 1)  # @26
            if left > 0 and j < len(adj[u]):  # @28
                child = (left - 1) * n + adj[u][j]  # @29
                if done[child] == 0:  # @30
                    stack.append(child)  # @31
                else:  # @33
                    ways[state] += ways[child]  # @34
                    cursor[state] += 1  # @35
            else:  # @38
                done[state] = 1  # @39
                stack.pop()  # @40
        return ways[k * n]  # @43
# %%
def solve(data, s):
    n=data.range(data.num(),2,10)
    relation=data.grid()
    data.check(len(relation)>=0 and len(relation)<=20 and (len(relation)==0 or len(relation[0])==2),"数据尺寸无效。")
    for row in relation:
        for x in row: data.range(x,0,n-1)
    k=data.range(data.num(),1,5)
    return s.numWays(n,relation,k)
