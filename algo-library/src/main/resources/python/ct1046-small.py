class Solution:  # @4 封装解法，每次处理一组独立输入。
    def canReorderDoubled(self, nums: list[int]) -> bool:  # @5
        n = len(nums)  # @6
        absolute = [0] * (n)  # @7
        for i in range(0, n):  # @8
            absolute[i] = abs(nums[i])  # @9
        order = [0] * n  # @11
        for i in range(0, n):  # @12
            order[i] = i  # @13
        order.sort(key=lambda i: absolute[i])  # @15
        freq = {}  # @16
        for x in nums:  # @17
            freq[x] = freq.get(x,0) + 1  # @18
        for i in order:  # @20
            x = nums[i]  # @21
            if freq[x] > 0:  # @22
                freq[x] -= 1  # @23
                y = 2 * x  # @24
                if freq.get(y,0) == 0:  # @25
                    return False  # @26
                freq[y] -= 1  # @28
        return True  # @31
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=2 and len(a)<=40,"数据尺寸无效。")
    for x in a: data.range(x,-100000,100000)
    data.check(len(a) % 2 == 0,"需要偶数个数。")
    return s.canReorderDoubled(a)
