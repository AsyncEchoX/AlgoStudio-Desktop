class Solution:  # @4 封装解法，每次处理一组独立输入。
    def summaryRanges(self, nums: list[int]) -> list[str]:  # @5
        n = len(nums)  # @6
        out = []  # @7
        first = 0  # @8
        while first < n:  # @9
            lo = first + 1  # @10
            hi = n  # @11
            while lo < hi:  # @12
                mid = (lo + hi) // 2  # @13
                if nums[mid] - nums[first] == mid - first:  # @14
                    lo = mid + 1  # @15
                else:  # @17
                    hi = mid  # @18
            last = lo - 1  # @21
            label = str(nums[first])  # @22
            if first < last:  # @23
                label += "->" + str(nums[last])  # @24
            out.append(label)  # @26
            first = last + 1  # @27
        return out  # @29
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a) <= 48,"数组长度过大。")
    data.check(all(x<y for x,y in zip(a,a[1:])),"需要严格升序。")
    return s.summaryRanges(a)
