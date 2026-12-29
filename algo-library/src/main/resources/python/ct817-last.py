class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numKLenSubstrNoRepeats(self, s: str, k: int) -> int:  # @5
        n = len(s)  # @6
        ans = 0  # @7
        last = [0] * (26)  # @8
        left = 0  # @9
        for r in range(0, n):  # @10
            x = ord(s[r]) - ord('a')  # @11
            left = max(left, last[x])  # @12
            last[x] = r + 1  # @13
            if r - left + 1 >= k:  # @14
                ans += 1  # @15
        return ans  # @18
# %%
def solve(data, s):
    t=data.line()
    data.check(re.fullmatch("[a-z]{1,48}",t),"输入小写字母串。")
    k=data.range(data.num(),1,10000)
    return s.numKLenSubstrNoRepeats(t,k)
