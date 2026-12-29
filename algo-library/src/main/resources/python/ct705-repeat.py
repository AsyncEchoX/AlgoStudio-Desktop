class Solution:  # @4 封装本题解法。
    def maxRepeating(self, sequence: str, word: str) -> int:  # @5
        n = len(sequence)  # @6
        m = len(word)  # @7
        best = 0  # @8
        repeat = ""  # @9
        while len(repeat) + m <= n:  # @10
            repeat += word  # @11
            hit = repeat in sequence  # @12
            if not hit:  # @13
                break  # @14
            best += 1  # @16
        return best  # @18
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,48)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    b = data.line()
    data.range(len(b),1,16)
    data.check(all('a' <= ch <= 'z' for ch in b),"请检查字符串字符。")
    return s.maxRepeating(a, b)
