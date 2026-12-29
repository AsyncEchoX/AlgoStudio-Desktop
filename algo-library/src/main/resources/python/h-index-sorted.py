class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def hIndex(self, citations: list[int]) -> int:  # @5
        citations.sort()  # @6
        h = 0  # @7
        for i in range(len(citations) - 1, -1, -1):  # @8
            if citations[i] < h + 1:  # @9
                break  # @10
            h += 1  # @12
        return h  # @14
# %%
def solve(data, s):
    citations = data.ints()
    data.check(0 <= len(citations) and len(citations) <= 60, "citations 长度应在 0 到 60 之间。")
    for item in citations:
        data.check(0 <= item and item <= 1000000000, "citations 每个值应在 0 至 1000000000 之间。")
    return s.hIndex(citations)
