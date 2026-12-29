class Solution:  # @4 封装解法，每次处理一组独立输入。
    def isNumber(self, s: str) -> bool:  # @5
        n = len(s)  # @6
        digit = False  # @7
        dot = False  # @8
        exp = False  # @9
        for i in range(0, n):  # @10
            c = s[i]  # @11
            if '0' <= c <= '9':  # @12
                digit = True  # @13
                continue  # @14
            if c in '+-':  # @16
                allowed = i == 0 or s[i-1] in 'eE'  # @17
                if allowed:  # @18
                    continue  # @19
                return False  # @21
            if c == '.':  # @23
                if dot or exp:  # @24
                    return False  # @25
                dot = True  # @27
                continue  # @28
            if c in 'eE':  # @30
                if exp or not digit:  # @31
                    return False  # @32
                exp = True  # @34
                digit = False  # @35
                continue  # @36
            return False  # @38
        return digit  # @40
# %%
def solve(data, s):
    text = data.line()
    data.check(1 <= len(text) <= 64 and all(32 <= ord(c) <= 126 for c in text), "输入 1 到 64 个可打印 ASCII 字符。")
    return s.isNumber(text)
