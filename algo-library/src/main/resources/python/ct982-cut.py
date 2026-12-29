class Solution:  # @4 封装本题解法。
    def minFlipsMonoIncr(self, s: str) -> int:  # @5
        n = len(s)  # @6
        cost = 0  # @7
        for i in range(0, n):  # @8
            if s[i] == '0':  # @9
                cost += 1  # @10
        best = cost  # @13
        for i in range(0, n):  # @14
            if s[i] == '1':  # @15
                cost += 1  # @16
            else:  # @17
                cost -= 1  # @18
            best = min(best, cost)  # @20
        return best  # @22
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,120)
    data.check(all(ch in "01" for ch in a),"请检查字符串字符。")
    return s.minFlipsMonoIncr(a)
