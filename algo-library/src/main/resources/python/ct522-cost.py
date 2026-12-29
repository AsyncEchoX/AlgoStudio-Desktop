class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minJump(self, jump: list[int]) -> int:  # @5
        n = len(jump)  # @6
        cost = [0] * (n + 1)  # @7
        cost[:] = [n + 1] * (n + 1)  # @8
        cost[n] = 0  # @9
        for r in range(0, n):  # @10
            changed = False  # @11
            for i in range(0, n):  # @12
                right = min(n, i + jump[i])  # @13
                best = 1 + cost[right]  # @14
                for j in range(0, i):  # @15
                    best = min(best, 1 + cost[j])  # @16
                if best < cost[i]:  # @18
                    cost[i] = best  # @19
                    changed = True  # @20
            if not changed:  # @23
                break  # @24
        return cost[0]  # @27
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a), 1, 16)
    for x in a:
        data.range(x, 1, 100)
    return s.minJump(a)
