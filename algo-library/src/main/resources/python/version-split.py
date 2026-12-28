class Solution:  # @4 把解法和辅助方法放在同一类中。
    def compareVersion(self, first: str, second: str) -> int:  # @5
        x = first.split('.')  # @6
        y = second.split('.')  # @7
        for i in range(max(len(x), len(y))):  # @8
            a = self.clean(x[i] if i < len(x) else '0')  # @9
            b = self.clean(y[i] if i < len(y) else '0')  # @10
            cmp = (a > b) - (a < b) if len(a) == len(b) else len(a) - len(b)  # @11
            if cmp != 0:  # @12
                return -1 if cmp < 0 else 1  # @13
        return 0  # @16

    def clean(self, s: str) -> str:  # @18
        k = 0  # @19
        while k + 1 < len(s) and s[k] == '0':  # @20
            k += 1  # @- 更新 k，供下一步使用。
        return s[k:]  # @21
# %%
def solve(data, s):
    a = data.line()
    b = data.line()
    for v in [a, b]:
        data.check(len(v) <= 120 and re.fullmatch('[0-9]+([.][0-9]+)*', v), '版本号由数字段和点构成，每行最多 120 个字符')
    return s.compareVersion(a, b)
