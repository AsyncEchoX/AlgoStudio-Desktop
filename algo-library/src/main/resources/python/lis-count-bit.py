class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def findNumberOfLIS(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        sortedValues = nums.copy()  # @7
        sortedValues.sort()  # @8
        lengths = [0] * (n + 1)  # @9
        counts = [0] * (n + 1)  # @10
        best = 0  # @11
        ans = 0  # @12
        for x in nums:  # @13
            low = 0  # @14
            high = n  # @15
            while low < high:  # @16
                mid = (low + high) // 2  # @17
                if sortedValues[mid] < x:  # @18
                    low = mid + 1  # @19
                else:  # @20
                    high = mid  # @21
            p = low  # @24
            length = 0  # @25
            ways = 0  # @26
            while p > 0:  # @27
                if lengths[p] > length:  # @28
                    length = lengths[p]  # @29
                    ways = counts[p]  # @30
                else:  # @31
                    if lengths[p] == length:  # @32
                        ways += counts[p]  # @33
                p -= p & -p  # @36
            if length == 0:  # @38
                ways = 1  # @39
            length += 1  # @41
            p = low + 1  # @42
            while p <= n:  # @43
                if lengths[p] < length:  # @44
                    lengths[p] = length  # @45
                    counts[p] = ways  # @46
                else:  # @47
                    if lengths[p] == length:  # @48
                        counts[p] += ways  # @49
                p += p & -p  # @52
            if length > best:  # @54
                best = length  # @55
                ans = ways  # @56
            else:  # @57
                if length == best:  # @58
                    ans += ways  # @59
        return ans  # @63
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 32, "nums 长度应在 0 到 32 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    return s.findNumberOfLIS(nums)
