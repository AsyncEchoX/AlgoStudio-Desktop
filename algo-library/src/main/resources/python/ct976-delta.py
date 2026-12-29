class Solution:  # @4 封装本题解法。
    def twoCitySchedCost(self, costs: list[list[int]]) -> int:  # @5
        n = len(costs)  # @6
        half = n // 2  # @7
        delta = [0] * (n)  # @8
        total = 0  # @9
        for i in range(0, n):  # @10
            total += costs[i][1]  # @11
            delta[i] = costs[i][0] - costs[i][1]  # @12
        delta.sort()  # @14
        for i in range(0, half):  # @15
            total += delta[i]  # @16
        return total  # @18
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,32)
    data.range(len(a[0]),2,2)
    for row in a:
        for v in row:
            data.range(v,1,1000)
    data.check(len(a)%2==0,"人数为偶数。")
    return s.twoCitySchedCost(a)
