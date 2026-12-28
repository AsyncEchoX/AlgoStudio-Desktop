class Solution:  # @4 把解法和辅助方法放在同一类中。
    def partitionLabels(self, s: str) -> list[int]:  # @5
        last = {}  # @6
        for i in range(len(s)):  # @7
            last[s[i]] = i  # @8
        ans = []  # @10
        start, end = 0, 0  # @11
        for i in range(len(s)):  # @12
            end = max(end, last.get(s[i]))  # @13
            if i == end:  # @14
                ans.append(i - start + 1)  # @15
                start = i + 1  # @16
        return ans  # @19
# %%
def solve(data, s):
    text = data.units()
    data.check(len(text) <= 128, '最多 128 个字符')
    return s.partitionLabels(text)
