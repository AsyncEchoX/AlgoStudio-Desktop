class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def combine(self, n: int, k: int) -> list[list[int]]:  # @5
        path = []  # @6
        for i in range(k):  # @7
            path.append(i + 1)  # @8
        ans = []  # @10
        while True:  # @11
            ans.append(path.copy())  # @12
            pivot = k - 1  # @13
            while pivot >= 0 and path[pivot] == n - k + pivot + 1:  # @14
                pivot -= 1  # @15
            if pivot < 0:  # @17
                break  # @18
            path[pivot] += 1  # @20
            for j in range(pivot + 1, k):  # @21
                path[j] = path[j - 1] + 1  # @22
        return ans  # @25
# %%
def solve(data, s):
    n = data.num()
    k = data.num()
    data.check(0 <= k and k <= n and n <= 8, "请满足 0 ≤ k ≤ n ≤ 8。")
    return s.combine(n, k)
