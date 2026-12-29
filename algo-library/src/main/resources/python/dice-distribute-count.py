class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def dicesProbability(self, n: int) -> list[float]:  # @5
        ways = [0.0] * 1  # @6
        ways[0] = 1.0  # @7
        total = 1.0  # @8
        for count in range(1, n + 1):  # @9
            length = 5 * count + 1  # @10
            nxt = [0.0] * length  # @11
            for pos in range(len(ways)):  # @12
                for face in range(6):  # @13
                    nxt[pos + face] += ways[pos]  # @14
            ways = nxt  # @17
            total *= 6.0  # @18
        for i in range(len(ways)):  # @20
            ways[i] = ways[i] / total  # @21
        return ways  # @23
# %%
def solve(data, s):
    n = data.num()
    data.check(1 <= n and n <= 11, "n 取值为 1 至 11。")
    return [f"{p:.8f}" for p in s.dicesProbability(n)]
