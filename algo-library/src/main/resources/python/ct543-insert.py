class Solution:  # @4 封装解法，每次处理一组独立输入。
    def customSortString(self, order: str, s: str) -> str:  # @5
        rank = [0] * (26)  # @6
        for i in range(0, 26):  # @7
            rank[i] = 26 + i  # @8
        m = len(order)  # @10
        for i in range(0, m):  # @11
            rank[ord(order[i]) - ord('a')] = i  # @12
        a = list(s)  # @14
        n = len(a)  # @15
        for i in range(1, n):  # @16
            key = a[i]  # @17
            j = i  # @18
            while j > 0 and rank[ord(a[j-1]) - ord('a')] > rank[ord(key) - ord('a')]:  # @19
                a[j] = a[j-1]  # @20
                j -= 1  # @21
            a[j] = key  # @23
        return ''.join(a)  # @25
# %%
def solve(data, s):
    order, text = data.line(), data.line()
    data.range(len(order), 1, 26)
    data.range(len(text), 1, 48)
    data.check(all('a' <= c <= 'z' for c in order + text), "需要小写字母。")
    data.check(len(set(order)) == len(order), "顺序串中不能有重复字母。")
    return s.customSortString(order, text)
