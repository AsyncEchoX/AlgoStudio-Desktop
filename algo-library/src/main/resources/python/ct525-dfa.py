class Solution:  # @4 封装解法，每次处理一组独立输入。
    def isNumber(self, s: str) -> bool:  # @5
        n = len(s)  # @6
        table = [[2, 1, 4, -1, -1], [2, -1, 4, -1, -1], [2, -1, 3, 6, -1], [5, -1, -1, 6, -1], [5, -1, -1, -1, -1], [5, -1, -1, 6, -1], [8, 7, -1, -1, -1], [8, -1, -1, -1, -1], [8, -1, -1, -1, -1]]  # @7
        state = 0  # @8
        for i in range(0, n):  # @9
            c = s[i]  # @10
            kind = 4  # @11
            if '0' <= c <= '9':  # @12
                kind = 0  # @13
            if c in '+-':  # @15
                kind = 1  # @16
            if c == '.':  # @18
                kind = 2  # @19
            if c in 'eE':  # @21
                kind = 3  # @22
            state = table[state][kind]  # @24
            if state < 0:  # @25
                return False  # @26
        return state in (2, 3, 5, 8)  # @29
# %%
def solve(data, s):
    text = data.line()
    data.check(1 <= len(text) <= 64 and all(32 <= ord(c) <= 126 for c in text), "输入 1 到 64 个可打印 ASCII 字符。")
    return s.isNumber(text)
