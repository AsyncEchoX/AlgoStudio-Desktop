class Solution:  # @4 把解法和辅助方法放在同一类中。
    def restoreIpAddresses(self, s: str) -> list[str]:  # @5
        ans = []  # @6
        if len(s) < 4 or len(s) > 12:  # @7
            return ans  # @8
        parts = []  # @10
        self.cut(s, 0, parts, ans)  # @11
        return ans  # @12

    def cut(self, s: str, start: int, parts: list[str], ans: list[str]) -> None:  # @15
        left = 4 - len(parts)  # @16
        if left == 0:  # @17
            ans.append('.'.join(parts))  # @18
            return  # @19
        rest = len(s) - start  # @21
        low = max(1, rest - 3 * (left - 1))  # @22
        high = min(3, rest - (left - 1))  # @23
        value = 0  # @24
        for span in range(1, high + 1):  # @25
            if span > 1 and s[start] == '0':  # @26
                return  # @27
            value = value * 10 + ord(s[start + span - 1]) - ord('0')  # @29
            if value > 255:  # @30
                return  # @31
            if span >= low:  # @33
                parts.append(s[start:start + span])  # @34
                self.cut(s, start + span, parts, ans)  # @35
                parts.pop()  # @36
        return  # @39
# %%
def solve(data, s):
    x = data.line()
    data.check(re.fullmatch('[0-9]{1,20}', x), '输入 1 至 20 位数字，不带点')
    return s.restoreIpAddresses(x)
