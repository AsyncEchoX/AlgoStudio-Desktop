class Solution:  # @4 封装解法，每次处理一组独立输入。
    def pancakeSort(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        out = []  # @7
        origin = [0] * (n + 1)  # @8
        for i in range(0, n):  # @9
            origin[nums[i]] = i  # @10
        for size in range(n,1,-1):  # @12
            p = origin[size]  # @13
            for k in out:  # @14
                if p < k:  # @15
                    p = k - 1 - p  # @16
            if p != size - 1:  # @19
                if p > 0:  # @20
                    out.append(p + 1)  # @21
                out.append(size)  # @23
        return out  # @26
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=16,"数据尺寸无效。")
    for x in a: data.range(x,1,16)
    data.check(sorted(a)==list(range(1,len(a)+1)),"需要排列。")
    return s.pancakeSort(a)
