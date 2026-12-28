class Solution:  # @4 把解法和辅助方法放在同一类中。
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:  # @5
        start = 0  # @6
        tank, total = 0, 0  # @7
        for i in range(len(gas)):  # @8
            delta = gas[i] - cost[i]  # @9
            total += delta  # @10
            tank += delta  # @11
            if tank < 0:  # @12
                start = i + 1  # @13
                tank = 0  # @14
        return start if len(gas) > 0 and total >= 0 else -1  # @17
# %%
def solve(data, s):
    gas = data.ints()
    cost = data.ints()
    data.check(len(gas) == len(cost), '两行站点数必须相同')
    for x in gas:
        data.check(x >= 0, '加油量必须非负')
    for x in cost:
        data.check(x >= 0, '耗油量必须非负')
    return s.canCompleteCircuit(gas, cost)
