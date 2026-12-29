class Solution:  # @4 封装解法，每次处理一组独立输入。
    def duplicateZeros(self, nums: list[int]) -> None:  # @5
        n = len(nums)  # @6
        write = n - 1  # @7
        for i in range(0, n):  # @8
            if nums[i] == 0:  # @9
                write += 1  # @10
        for i in range(n-1,-1,-1):  # @13
            x = nums[i]  # @14
            copies = 2 if x == 0 else 1  # @15
            for j in range(0, copies):  # @16
                if write < n:  # @17
                    nums[write] = x  # @18
                write -= 1  # @20
        return  # @23
# %%
def solve(data, s):
    a=data.ints()
    data.check(1<=len(a)<=32,"数组长度无效。")
    for x in a: data.range(x,0,9)
    s.duplicateZeros(a)
    return a
