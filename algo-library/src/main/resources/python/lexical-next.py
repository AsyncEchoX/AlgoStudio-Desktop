class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def lexicalOrder(self, n: int) -> list[int]:  # @5
        ans = []  # @6
        current = 1  # @7
        for i in range(n):  # @8
            ans.append(current)  # @9
            if i + 1 == n:  # @10
                break  # @11
            if current * 10 <= n:  # @13
                current *= 10  # @14
            else:  # @15
                while current % 10 == 9 or current + 1 > n:  # @16
                    current //= 10  # @17
                current += 1  # @19
        return ans  # @22
# %%
def solve(data, s):
    n = data.num()
    data.check(1 <= n and n <= 160, "n 取值为 1 至 160。")
    return s.lexicalOrder(n)
