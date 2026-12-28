class Solution:  # @4 把解法和辅助方法放在同一类中。
    def findContentChildren(self, g: list[int], s: list[int]) -> int:  # @5
        g.sort()  # @6
        s.sort()  # @7
        i = 0  # @8
        j = 0  # @- 内层扫描从第一个位置重新开始。
        while j < len(s) and i < len(g):  # @9
            if s[j] >= g[i]:  # @10
                i += 1  # @11
            j += 1  # @- 更新 j，供下一步使用。
        return i  # @14
# %%
def solve(data, s):
    g = data.ints()
    a = data.ints()
    for x in g:
        data.check(x > 0, '胃口必须是正整数')
    for x in a:
        data.check(x > 0, '尺寸必须是正整数')
    return s.findContentChildren(g, a)
