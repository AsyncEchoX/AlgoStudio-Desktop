class Solution:  # @4 封装解法，每次处理一组独立输入。
    def isNumber(self, s: str) -> bool:  # @5
        n = len(s)  # @6
        i = 0  # @7
        right = n  # @8
        while i < right and s[i] == ' ':  # @9
            i += 1  # @10
        while i < right and s[right - 1] == ' ':  # @12
            right -= 1  # @13
        dot = False  # @15
        exp = False  # @16
        digit = False  # @17
        left = i  # @18
        while i < right:  # @19
            c = s[i]  # @20
            if c >= '0' and c <= '9':  # @21
                digit = True  # @22
            else:  # @24
                if c == '.' and dot == False and exp == False:  # @25
                    dot = True  # @26
                else:  # @28
                    if (c == 'e' or c == 'E') and digit and exp == False:  # @29
                        exp = True  # @30
                        digit = False  # @31
                    else:  # @33
                        sign = c == '+' or c == '-'  # @34
                        first = i == left or s[i - 1] == 'e' or s[i - 1] == 'E'  # @35
                        if sign == False or first == False:  # @36
                            return False  # @37
            i += 1  # @42
        return digit  # @44
# %%
def solve(data, s):
    t=data.line()
    data.check(re.fullmatch("[a-zA-Z0-9+. -]{0,50}",t),"文本无效。")
    return s.isNumber(t)
