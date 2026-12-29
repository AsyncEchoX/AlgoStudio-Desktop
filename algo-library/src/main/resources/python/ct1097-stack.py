class Solution:  # @4 封装本题解法。
    def isValid(self, s: str) -> bool:  # @5
        n = len(s)  # @6
        stack = [""] * n  # @7
        top = 0  # @8
        for i in range(0, n):  # @9
            ch = s[i]  # @10
            if ch == 'c':  # @11
                if top < 2 or stack[top - 2] != 'a' or stack[top - 1] != 'b':  # @12
                    return False  # @13
                top -= 2  # @15
            else:  # @16
                stack[top] = ch  # @17
                top += 1  # @18
        return top == 0  # @21
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,120)
    data.check(all(ch in "abc" for ch in a),"请检查字符串字符。")
    return s.isValid(a)
