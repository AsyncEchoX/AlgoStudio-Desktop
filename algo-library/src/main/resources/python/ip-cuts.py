class Solution:  # @4 把解法和辅助方法放在同一类中。
    def restoreIpAddresses(self, s: str) -> list[str]:  # @5
        n = len(s)  # @6
        ans = []  # @7
        i = 1  # @- 跳过下标 0，从下一项开始检查。
        while i <= 3 and i < n:  # @8
            j = i + 1  # @- 仅检查 i 后面的位置，避免重复枚举。
            while j <= i + 3 and j < n:  # @9
                k = j + 1  # @- 把右侧计算结果保存到 k。
                while k <= j + 3 and k < n:  # @10
                    if n - k > 3:  # @11
                        k += 1  # @- 更新 k，供下一步使用。
                        continue  # @- 跳过本轮剩余代码，进入下一轮。
                    a, b = s[:i], s[i:j]  # @12
                    c, d = s[j:k], s[k:]  # @13
                    if self.valid(a) and self.valid(b) and self.valid(c) and self.valid(d):  # @14
                        ans.append(a + '.' + b + '.' + c + '.' + d)  # @15
                    k += 1  # @- 更新 k，供下一步使用。
                j += 1  # @- 更新 j，供下一步使用。
            i += 1  # @- 更新 i，供下一步使用。
        return ans  # @20

    def valid(self, part: str) -> bool:  # @22
        return (len(part) == 1 or part[0] != '0') and int(part) <= 255  # @23
# %%
def solve(data, s):
    x = data.line()
    data.check(re.fullmatch('[0-9]{1,20}', x), '输入 1 至 20 位数字，不带点')
    return s.restoreIpAddresses(x)
