class Solution:  # @4 封装本题解法。
    def equalSubstring(self, s: str, target: str, maxCost: int) -> int:  # @5
        n = len(s)  # @6
        best = 0  # @7
        cost = 0  # @8
        left = 0  # @9
        for right in range(0, n):  # @10
            cost += abs(ord(s[right]) - ord(target[right]))  # @11
            while cost > maxCost:  # @12
                cost -= abs(ord(s[left]) - ord(target[left]))  # @13
                left += 1  # @14
            best = max(best, right - left + 1)  # @16
        return best  # @18
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,48)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    b = data.line()
    data.range(len(b),1,48)
    data.check(all('a' <= ch <= 'z' for ch in b),"请检查字符串字符。")
    c = data.range(data.num(),0,1000000)
    data.check(len(a)==len(b),"请输入等长字符串。")
    return s.equalSubstring(a, b, c)
