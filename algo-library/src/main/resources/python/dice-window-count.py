class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def dicesProbability(self, n: int) -> list[float]:  # @5
        ways = [0.0] * 1  # @6
        ways[0] = 1.0  # @7
        total = 1.0  # @8
        for count in range(1, n + 1):  # @9
            length = 5 * count + 1  # @10
            nxt = [0.0] * length  # @11
            window = 0.0  # @12
            for offset in range(len(nxt)):  # @13
                if offset < len(ways):  # @14
                    window += ways[offset]  # @15
                if offset >= 6:  # @17
                    window -= ways[offset - 6]  # @18
                nxt[offset] = window  # @20
            ways = nxt  # @22
            total *= 6.0  # @23
        for i in range(len(ways)):  # @25
            ways[i] = ways[i] / total  # @26
        return ways  # @28
# %%
def solve(data, s):
    n = data.num()
    data.check(1 <= n and n <= 11, "n 取值为 1 至 11。")
    return [f"{p:.8f}" for p in s.dicesProbability(n)]
