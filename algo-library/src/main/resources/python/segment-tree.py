class Solution:  # @4 把解法和辅助方法放在同一类中。
    class NumArray:  # @5
        def __init__(self, a: list[int]):  # @9
            self.n = len(a)  # @10
            self.sum = [0] * 4 * self.n  # @11
            self.build(1, 0, self.n, a)  # @12

        def build(self, p: int, l: int, r: int, a: list[int]) -> None:  # @15
            if r - l == 1:  # @16
                self.sum[p] = a[l]  # @17
            else:  # @18
                mid = l + (r - l) // 2  # @19
                self.build(2 * p, l, mid, a)  # @20
                self.build(2 * p + 1, mid, r, a)  # @21
                self.sum[p] = self.sum[2 * p] + self.sum[2 * p + 1]  # @22
            return  # @24

        def update(self, index: int, val: int) -> None:  # @27
            self.set(1, 0, self.n, index, val)  # @28

        def set(self, p: int, l: int, r: int, i: int, val: int) -> None:  # @31
            if r - l == 1:  # @32
                self.sum[p] = val  # @33
            else:  # @34
                mid = l + (r - l) // 2  # @35
                if i < mid:  # @36
                    self.set(2 * p, l, mid, i, val)  # @- 目标下标在左半区间，递归修改左子树。
                else:  # @- 前面的条件都不成立时，进入这个分支。
                    self.set(2 * p + 1, mid, r, i, val)  # @37
                self.sum[p] = self.sum[2 * p] + self.sum[2 * p + 1]  # @38
            return  # @40

        def range(self, left: int, right: int) -> int:  # @43
            ans = self.query(1, 0, self.n, left, right + 1)  # @44
            return ans  # @45 返回各命中子区间的和。

        def query(self, p: int, l: int, r: int, ql: int, qr: int) -> int:  # @48
            if ql <= l and r <= qr:  # @49
                return self.sum[p]  # @50
            mid = l + (r - l) // 2  # @52
            ans = 0  # @53
            ans += self.query(2 * p, l, mid, ql, qr) if ql < mid else 0  # @54
            ans += self.query(2 * p + 1, mid, r, ql, qr) if mid < qr else 0  # @55
            return ans  # @56

        def sumRange(self, left: int, right: int) -> int:  # @59
            return self.range(left, right)  # @60

    def apply(self, nums: list[int], ops: list[list[int]]) -> list[int]:  # @64
        a = Solution.NumArray(nums)  # @65
        out = []  # @66
        for op in ops:  # @67
            if op[0] == 1:  # @68
                a.update(op[1], op[2])  # @- 执行 a.update(op[1], op[2])。
            else:  # @- 前面的条件都不成立时，进入这个分支。
                out.append(a.range(op[1], op[2]))  # @69
        return out  # @71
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
