class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def superEggDrop(self, k: int, n: int) -> int:  # @5
        left = 0  # @6
        right = n  # @7
        while left < right:  # @8
            moves = left + (right - left) // 2  # @9
            term = 1  # @10
            covers = 0  # @11
            for j in range(1, min(k, moves) + 1):  # @12
                term = term * (moves - j + 1) // j  # @13
                covers += term  # @14
                if covers >= n:  # @15
                    break  # @16
            if covers >= n:  # @19
                right = moves  # @20
            else:  # @21
                left = moves + 1  # @22
        return left  # @25
# %%
def solve(data, s):
    k = data.num()
    n = data.num()
    data.check(1 <= k and k <= 20, "k 取值为 1 至 20。")
    data.check(0 <= n and n <= 100000, "n 取值为 0 至 100000。")
    return s.superEggDrop(k, n)
