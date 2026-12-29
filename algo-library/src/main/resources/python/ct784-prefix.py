class Solution:  # @4 封装本题解法。
    def equalSubstring(self, s: str, target: str, maxCost: int) -> int:  # @5
        n = len(s)  # @6
        best = 0  # @7
        prefix = [0] * (n + 1)  # @8
        for end in range(1, n + 1):  # @9
            i = end - 1  # @10
            prefix[end] = prefix[i] + abs(ord(s[i]) - ord(target[i]))  # @11
            lo = 0  # @12
            hi = end  # @13
            while lo < hi:  # @14
                mid = (lo + hi) // 2  # @15
                if prefix[end] - prefix[mid] <= maxCost:  # @16
                    hi = mid  # @17
                else:  # @18
                    lo = mid + 1  # @19
            best = max(best, end - lo)  # @22
        return best  # @24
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
