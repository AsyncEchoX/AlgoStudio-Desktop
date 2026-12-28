class Solution:  # @4 把解法和辅助方法放在同一类中。
    class NumArray:  # @5
        def __init__(self, source: list[int]):  # @9
            self.nums = source[:]  # @10
            self.bit = [0] * (len(self.nums) + 1)  # @11
            for i in range(1, len(self.bit)):  # @12
                self.bit[i] += self.nums[i - 1]  # @13
                parent = i + (i & -i)  # @14
                if parent < len(self.bit):  # @15
                    self.bit[parent] += self.bit[i]  # @16
            return  # @19

        def update(self, index: int, val: int) -> None:  # @22
            delta = val - self.nums[index]  # @23
            self.nums[index] = val  # @24
            i = index + 1  # @- 把右侧计算结果保存到 i。
            while i < len(self.bit):  # @25
                self.bit[i] += delta  # @26
                i += i & -i  # @- 更新 i，供下一步使用。

        def prefix(self, k: int) -> int:  # @30
            subtotal = 0  # @31
            i = k  # @- 把右侧计算结果保存到 i。
            while i > 0:  # @32
                subtotal += self.bit[i]  # @33
                i -= i & -i  # @- 更新 i，供下一步使用。
            return subtotal  # @35

        def range(self, left: int, right: int) -> int:  # @38
            a = self.prefix(right + 1)  # @39
            b = self.prefix(left)  # @40
            return a - b  # @41

        def sumRange(self, left: int, right: int) -> int:  # @44
            return self.range(left, right)  # @45

    def apply(self, nums: list[int], ops: list[list[int]]) -> list[int]:  # @48
        a = Solution.NumArray(nums)  # @49
        out = []  # @50
        for op in ops:  # @51
            if op[0] == 1:  # @52
                a.update(op[1], op[2])  # @- 按赋值命令更新原值与经过的树状数组单元。
            else:  # @- 前面的条件都不成立时，进入这个分支。
                out.append(a.range(op[1], op[2]))  # @53
        return out  # @55
# %%
def solve(data, s):
    nums = data.ints()
    data.check(len(nums) >= 1 and len(nums) <= 32, '请输入 1 至 32 个数')
    ops = data.grid()
    data.check(len(ops) <= 30, '最多演示 30 次操作')
    for op in ops:
        data.check(len(op) == 3 and (op[0] == 0 or op[0] == 1), '求和用 0 l r，赋值用 1 i x')
        data.range(op[1], 0, len(nums) - 1)
        if op[0] == 0:
            data.range(op[2], op[1], len(nums) - 1)
    return s.apply(nums, ops)
