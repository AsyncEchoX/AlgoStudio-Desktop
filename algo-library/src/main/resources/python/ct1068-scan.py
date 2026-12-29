class Solution:  # @4 封装解法，每次处理一组独立输入。
    def summaryRanges(self, nums: list[int]) -> list[str]:  # @5
        n = len(nums)  # @6
        out = []  # @7
        first = 0  # @8
        while first < n:  # @9
            last = first  # @10
            while last + 1 < n and nums[last + 1] - nums[last] == 1:  # @11
                last += 1  # @12
            label = str(nums[first])  # @14
            if first < last:  # @15
                label += "->" + str(nums[last])  # @16
            out.append(label)  # @18
            first = last + 1  # @19
        return out  # @21
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a) <= 48,"数组长度过大。")
    data.check(all(x<y for x,y in zip(a,a[1:])),"需要严格升序。")
    return s.summaryRanges(a)
