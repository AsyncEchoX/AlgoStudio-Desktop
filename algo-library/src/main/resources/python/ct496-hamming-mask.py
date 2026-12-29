class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def hammingWeight(self, n: int) -> int:  # @5
        count = 0  # @6
        for i in range(32):  # @7
            mask = 1 << i  # @8
            if (n & mask) != 0:  # @9
                count += 1  # @10
        return count  # @13
# %%
def solve(data, s):
    token = data.line().strip()
    data.check(re.fullmatch(r"[+-]?\d+", token), "请填写十进制整数。")
    n = int(token)
    data.check(0 <= n and n <= 4294967295, "n 取值为 0 至 4294967295。")
    return s.hammingWeight(n)
