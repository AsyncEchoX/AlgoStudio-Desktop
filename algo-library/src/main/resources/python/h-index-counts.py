class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def hIndex(self, citations: list[int]) -> int:  # @5
        n = len(citations)  # @6
        bucket = [0] * (n + 1)  # @7
        for x in citations:  # @8
            index = min(x, n)  # @9
            bucket[index] += 1  # @10
        count = 0  # @12
        for h in range(n, 0, -1):  # @13
            count += bucket[h]  # @14
            if count >= h:  # @15
                return h  # @16
        return 0  # @19
# %%
def solve(data, s):
    citations = data.ints()
    data.check(0 <= len(citations) and len(citations) <= 60, "citations 长度应在 0 到 60 之间。")
    for item in citations:
        data.check(0 <= item and item <= 1000000000, "citations 每个值应在 0 至 1000000000 之间。")
    return s.hIndex(citations)
