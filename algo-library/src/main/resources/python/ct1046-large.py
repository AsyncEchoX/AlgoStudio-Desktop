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
        used = [0] * (n)  # @16
        for step in range(0, n):  # @17
            pos = n - 1 - step  # @18
            i = order[pos]  # @19
            if used[i] == 0:  # @20
                x = nums[i]  # @21
                if x % 2 != 0:  # @22
                    return False  # @23
                mate = -1  # @25
                for j in range(0, pos):  # @26
                    v = order[j]  # @27
                    if used[v] == 0 and nums[v] == x // 2:  # @28
                        mate = v  # @29
                        break  # @30
                if mate < 0:  # @33
                    return False  # @34
                used[i] = 1  # @36
                used[mate] = 1  # @37
        return True  # @40
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=2 and len(a)<=40,"数据尺寸无效。")
    for x in a: data.range(x,-100000,100000)
    data.check(len(a) % 2 == 0,"需要偶数个数。")
    return s.canReorderDoubled(a)
