class Solution:  # @4 把解法和辅助方法放在同一类中。
    def isValid(self, s: str) -> bool:  # @5
        buf = list(s)  # @6
        i = 0  # @7
        while i + 1 < len(buf):  # @8
            x, y = buf[i], buf[i + 1]  # @9
            pair = (x == '(' and y == ')') or (x == '[' and y == ']') or (x == '{' and y == '}')  # @10
            if pair:  # @11
                del buf[i:i + 2]  # @12
                i = max(0, i - 1)  # @13
            else:  # @14
                i += 1  # @15
        return not buf  # @18
# %%
def solve(data, s):
    a = data.line()
    data.check(len(a) <= 128 and all('()[]{}'.find(c) >= 0 for c in a), '只允许六种括号，最多 128 个字符')
    return s.isValid(a)
