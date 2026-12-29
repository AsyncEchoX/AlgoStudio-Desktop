class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:  # @5
        n = len(gas)  # @6
        for start in range(n):  # @7
            tank = 0  # @8
            steps = 0  # @9
            while steps < n:  # @10
                pos = (start + steps) % n  # @11
                tank += gas[pos] - cost[pos]  # @12
                if tank < 0:  # @13
                    break  # @14
                steps += 1  # @16
            if steps == n:  # @18
                return start  # @19
        return -1  # @22
# %%
def solve(data, s):
    gas = data.ints()
    cost = data.ints()
    data.check(0 <= len(gas) and len(gas) <= 128, "gas 长度应在 0 到 128 之间。")
    for item in gas:
        data.check(0 <= item and item <= 2147483647, "gas 每个值应在 0 至 2147483647 之间。")
    data.check(0 <= len(cost) and len(cost) <= 128, "cost 长度应在 0 到 128 之间。")
    for item in cost:
        data.check(0 <= item and item <= 2147483647, "cost 每个值应在 0 至 2147483647 之间。")
    data.check(len(gas) == len(cost), "两行的站数须相同。")
    return s.canCompleteCircuit(gas, cost)
