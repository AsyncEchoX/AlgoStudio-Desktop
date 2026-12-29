class Solution:  # @4 封装本题解法。
    def isValid(self, s: str) -> bool:  # @5
        n = len(s)  # @6
        text = s  # @7
        while len(text) > 0:  # @8
            i = text.find("abc")  # @9
            if i < 0:  # @10
                return False  # @11
            text = text[:i] + text[i + 3:]  # @13
        return True  # @15
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,120)
    data.check(all(ch in "abc" for ch in a),"请检查字符串字符。")
    return s.isValid(a)
