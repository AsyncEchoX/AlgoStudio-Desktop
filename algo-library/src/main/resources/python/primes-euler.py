class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def countPrimes(self, n: int) -> int:  # @5
        composite = [False] * n  # @6
        primes = []  # @7
        for i in range(2, n):  # @8
            if not composite[i]:  # @9
                primes.append(i)  # @10
            for prime in primes:  # @12
                value = i * prime  # @13
                if value >= n:  # @14
                    break  # @15
                composite[value] = True  # @17
                if i % prime == 0:  # @18
                    break  # @19
        return len(primes)  # @23
# %%
def solve(data, s):
    n = data.num()
    data.check(0 <= n and n <= 256, "n 取值为 0 至 256。")
    return s.countPrimes(n)
