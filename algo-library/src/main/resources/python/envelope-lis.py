class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxEnvelopes(self, envelopes: list[list[int]]) -> int:  # @5
        envelopes.sort(key=lambda x: (x[0], -x[1]))  # @6
        tails = []  # @7
        for envelope in envelopes:  # @8
            height = envelope[1]  # @9
            left = 0  # @10
            right = len(tails)  # @11
            while left < right:  # @12
                mid = (left + right) // 2  # @13
                if tails[mid] < height:  # @14
                    left = mid + 1  # @15
                else:  # @16
                    right = mid  # @17
            if left == len(tails):  # @20
                tails.append(height)  # @21
            else:  # @22
                tails[left] = height  # @23
        return len(tails)  # @26
# %%
def solve(data, s):
    envelopes = data.grid()
    data.check(len(envelopes) <= 40, "最多 40 个信封。")
    for entryIn in envelopes:
        data.check(len(entryIn) == 2 and (1 <= entryIn[0] and entryIn[0] <= 1000000) and (1 <= entryIn[1] and entryIn[1] <= 1000000), "每个信封需要正整数宽度和高度，各不超过一百万。")
    return s.maxEnvelopes(envelopes)
