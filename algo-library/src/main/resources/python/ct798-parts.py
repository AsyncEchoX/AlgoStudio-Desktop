class Solution:  # @4 封装解法，每次处理一组独立输入。
    def isNumber(self, s: str) -> bool:  # @5
        n = len(s)  # @6
        i = 0  # @7
        right = n  # @8
        while i < right and s[i] == ' ':  # @9
            i += 1  # @10
        while i < right and s[right - 1] == ' ':  # @12
            right -= 1  # @13
        if i < right and (s[i] == '+' or s[i] == '-'):  # @15
            i += 1  # @16
        start = i  # @18
        while i < right and s[i] >= '0' and s[i] <= '9':  # @19
            i += 1  # @20
        digits = i - start  # @22
        if i < right and s[i] == '.':  # @23
            i += 1  # @24
            start = i  # @25
            while i < right and s[i] >= '0' and s[i] <= '9':  # @26
                i += 1  # @27
            digits += i - start  # @29
        if digits == 0:  # @31
            return False  # @32
        if i < right and (s[i] == 'e' or s[i] == 'E'):  # @34
            i += 1  # @35
            if i < right and (s[i] == '+' or s[i] == '-'):  # @36
                i += 1  # @37
            start = i  # @39
            while i < right and s[i] >= '0' and s[i] <= '9':  # @40
                i += 1  # @41
            if i == start:  # @43
                return False  # @44
        return i == right  # @47
# %%
def solve(data, s):
    t=data.line()
    data.check(re.fullmatch("[a-zA-Z0-9+. -]{0,50}",t),"文本无效。")
    return s.isNumber(t)
