class Solution:  # @4 封装本题解法。
    def getMaxLen(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        pos = 0  # @7
        neg = 0  # @8
        best = 0  # @9
        for i in range(0, n):  # @10
            p = 0  # @11
            q = 0  # @12
            if nums[i] > 0:  # @13
                p = pos + 1  # @14
                if neg > 0:  # @15
                    q = neg + 1  # @16
            if nums[i] < 0:  # @19
                q = pos + 1  # @20
                if neg > 0:  # @21
                    p = neg + 1  # @22
            pos = p  # @25
            neg = q  # @26
            best = max(best, pos)  # @27
        return best  # @29
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    return s.getMaxLen(a)
