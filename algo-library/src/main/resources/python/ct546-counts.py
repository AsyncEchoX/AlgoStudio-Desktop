class Solution:  # @4 封装本题解法。
    def splitArraySameAverage(self, nums: list[int]) -> bool:  # @5
        n = len(nums)  # @6
        total = 0  # @7
        for i in range(n):  # @8
            total += nums[i]  # @9
        limit = n // 2  # @11
        sums = []  # @12
        for k in range(limit + 1):  # @13
            sums.append(set())  # @14
        sums[0].add(0)  # @16
        for i in range(n):  # @17
            x = nums[i]  # @18
            for k in range(min(limit, i + 1), 0, -1):  # @19
                before = len(sums[k])  # @20
                for old in sums[k - 1]:  # @21
                    sums[k].add(old + x)  # @22
                added = len(sums[k]) - before  # @24
        for k in range(1, limit + 1):  # @27
            target = total * k  # @28
            if target % n == 0 and target // n in sums[k]:  # @29
                return True  # @30
        return False  # @33
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,14)
    for x in a:
        data.range(x,0,10000)
    return s.splitArraySameAverage(a)
