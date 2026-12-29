class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxNumber(self, a: list[int], b: list[int], k: int) -> list[int]:  # @5
        m = len(a)  # @6
        n = len(b)  # @7
        prev = []  # @8
        for i in range(m + 1):  # @9
            prev.append([])  # @10
            for j in range(n + 1):  # @11
                prev[i].append("")  # @12
        for size in range(1, k + 1):  # @15
            dp = []  # @16
            for i in range(m + 1):  # @17
                dp.append([])  # @18
                for j in range(n + 1):  # @19
                    dp[i].append("")  # @20
            for i in range(m, -1, -1):  # @23
                for j in range(n, -1, -1):  # @24
                    if m + n - i - j < size:  # @25
                        continue  # @26
                    best = ""  # @28
                    if i < m:  # @29
                        first = str(a[i]) + prev[i + 1][j]  # @30
                        best = first if first > dp[i + 1][j] else dp[i + 1][j]  # @31
                    if j < n:  # @33
                        second = str(b[j]) + prev[i][j + 1]  # @34
                        if dp[i][j + 1] > best:  # @35
                            best = dp[i][j + 1]  # @36
                        if second > best:  # @38
                            best = second  # @39
                    dp[i][j] = best  # @42
            prev = dp  # @45
        result = [0] * k  # @47
        answer = prev[0][0]  # @48
        for i in range(k):  # @49
            result[i] = ord(answer[i]) - ord('0')  # @50
        return result  # @52
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    k = data.num()
    data.check(0 <= len(a) and len(a) <= 12, "a 长度应在 0 到 12 之间。")
    for item in a:
        data.check(0 <= item and item <= 9, "a 每个值应在 0 至 9 之间。")
    data.check(0 <= len(b) and len(b) <= 12, "b 长度应在 0 到 12 之间。")
    for item in b:
        data.check(0 <= item and item <= 9, "b 每个值应在 0 至 9 之间。")
    data.check(len(a) + len(b) <= 16 and (0 <= k and k <= len(a) + len(b)), "两列共至多 16 个数字，k 不能超出总长度。")
    return s.maxNumber(a, b, k)
