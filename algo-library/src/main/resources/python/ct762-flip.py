class Solution:  # @4 封装解法，每次处理一组独立输入。
    def pancakeSort(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        out = []  # @7
        for size in range(n,1,-1):  # @8
            p = 0  # @9
            while nums[p] != size:  # @10
                p += 1  # @11
            if p != size - 1:  # @13
                if p > 0:  # @14
                    out.append(p + 1)  # @15
                    left = 0  # @16
                    right = p  # @17
                    while left < right:  # @18
                        temp = nums[left]  # @19
                        nums[left] = nums[right]  # @20
                        nums[right] = temp  # @21
                        left += 1  # @22
                        right -= 1  # @23
                out.append(size)  # @26
                left = 0  # @27
                right = size - 1  # @28
                while left < right:  # @29
                    temp = nums[left]  # @30
                    nums[left] = nums[right]  # @31
                    nums[right] = temp  # @32
                    left += 1  # @33
                    right -= 1  # @34
        return out  # @38
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=16,"数据尺寸无效。")
    for x in a: data.range(x,1,16)
    data.check(sorted(a)==list(range(1,len(a)+1)),"需要排列。")
    return s.pancakeSort(a)
