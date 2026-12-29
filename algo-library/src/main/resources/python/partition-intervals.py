class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def partitionLabels(self, text: str) -> list[int]:  # @5
        ans = []  # @6
        start = 0  # @7
        end = 0  # @8
        for i in range(len(text)):  # @9
            j = len(text) - 1  # @10
            while j > end and text[j] != text[i]:  # @11
                j -= 1  # @12
            end = max(end, j)  # @14
            if i == end:  # @15
                ans.append(i - start + 1)  # @16
                start = i + 1  # @17
        return ans  # @20
# %%
def solve(data, s):
    text = data.units()
    data.check(0 <= len(text) and len(text) <= 128, "text 长度应在 0 到 128 之间。")
    return s.partitionLabels(text)
