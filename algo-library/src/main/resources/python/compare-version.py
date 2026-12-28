class Solution:  # @4 把解法和辅助方法放在同一类中。
    def compareVersion(self, x: str, y: str) -> int:  # @5
        i, j = 0, 0  # @6
        m, n = len(x), len(y)  # @7
        while i < m or j < n:  # @8
            while i < m and x[i] == '0':  # @9
                i += 1  # @10
            while j < n and y[j] == '0':  # @12
                j += 1  # @13
            a, b = i, j  # @15
            while i < m and x[i] != '.':  # @16
                i += 1  # @17
            while j < n and y[j] != '.':  # @19
                j += 1  # @20
            if i - a != j - b:  # @22
                return 1 if i - a > j - b else -1  # @23
            for k in range(i - a):  # @25
                if x[a + k] != y[b + k]:  # @26
                    return 1 if x[a + k] > y[b + k] else -1  # @27
            if i < m:  # @30
                i += 1  # @- 更新 i，供下一步使用。
            if j < n:  # @31
                j += 1  # @- 更新 j，供下一步使用。
        return 0  # @33
# %%
def solve(data, s):
    a = data.line()
    b = data.line()
    for v in [a, b]:
        data.check(len(v) <= 120 and re.fullmatch('[0-9]+([.][0-9]+)*', v), '版本号由数字段和点构成，每行最多 120 个字符')
    return s.compareVersion(a, b)
