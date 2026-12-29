class Solution:  # @4 封装本题解法。
    def findContentChildren(self, g: list[int], s: list[int]) -> int:  # @5
        count = 0  # @6
        for need in g:  # @7
            best = -1  # @8
            for j in range(len(s)):  # @9
                if s[j] >= need and (best < 0 or s[j] < s[best]):  # @10
                    best = j  # @11
            if best >= 0:  # @14
                s[best] = 0  # @15
                count += 1  # @16
        return count  # @19
# %%
def solve(data, s):
    g = data.ints()
    a = data.ints()
    for x in g:
        data.check(x > 0, '胃口必须是正整数')
    for x in a:
        data.check(x > 0, '尺寸必须是正整数')
    return s.findContentChildren(g, a)
