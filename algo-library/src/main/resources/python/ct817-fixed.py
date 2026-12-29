class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numKLenSubstrNoRepeats(self, s: str, k: int) -> int:  # @5
        n = len(s)  # @6
        ans = 0  # @7
        freq = [0] * (26)  # @8
        kinds = 0  # @9
        for r in range(0, n):  # @10
            x = ord(s[r]) - ord('a')  # @11
            freq[x] += 1  # @12
            if freq[x] == 1:  # @13
                kinds += 1  # @14
            if r >= k:  # @16
                y = ord(s[r - k]) - ord('a')  # @17
                freq[y] -= 1  # @18
                if freq[y] == 0:  # @19
                    kinds -= 1  # @20
            if kinds == k:  # @23
                ans += 1  # @24
        return ans  # @27
# %%
def solve(data, s):
    t=data.line()
    data.check(re.fullmatch("[a-z]{1,48}",t),"输入小写字母串。")
    k=data.range(data.num(),1,10000)
    return s.numKLenSubstrNoRepeats(t,k)
