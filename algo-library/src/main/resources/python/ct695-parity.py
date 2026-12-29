class Solution:  # @4 封装本题解法。
    def getMaxLen(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        first = [-1, n]  # @7
        state = 0  # @8
        best = 0  # @9
        for i in range(0, n):  # @10
            if nums[i] == 0:  # @11
                state = 0  # @12
                first[0] = i  # @13
                first[1] = n  # @14
            else:  # @15
                if nums[i] < 0:  # @16
                    state = 1 - state  # @17
                if first[state] == n:  # @19
                    first[state] = i  # @20
                else:  # @21
                    best = max(best, i - first[state])  # @22
        return best  # @26
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    return s.getMaxLen(a)
