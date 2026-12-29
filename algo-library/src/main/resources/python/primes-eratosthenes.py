class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def countPrimes(self, n: int) -> int:  # @5
        composite = [False] * n  # @6
        total = 0  # @7
        for i in range(2, n):  # @8
            if composite[i]:  # @9
                continue  # @10
            total += 1  # @12
            start = i * i  # @13
            for j in range(start, n, i):  # @14
                composite[j] = True  # @15
        return total  # @18
# %%
def solve(data, s):
    n = data.num()
    data.check(0 <= n and n <= 256, "n 取值为 0 至 256。")
    return s.countPrimes(n)
