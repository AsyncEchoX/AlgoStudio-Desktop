class Solution:  # @4 把解法和辅助方法放在同一类中。
    def edit(self, src: list[int], ops: list[list[str]]) -> list[int]:  # @5
        a = src[:] + [0] * (64 - len(src))  # @6
        n = len(src)  # @7
        found = -1  # @8
        for i in range(len(ops)):  # @9
            op = ops[i]  # @10
            c = op[0]  # @11
            count = 3 if c == 'insert' else 1 if c == 'reverse' else 2  # @12
            if len(op) != count:  # @13
                raise ValueError('命令参数个数不对')  # @- 输入校验未通过，命令参数个数不对。
            if c == 'remove':  # @14
                p = int(op[1])  # @15
                if p < 0 or p >= n:  # @16
                    raise ValueError('删除位置越界')  # @- 输入校验未通过，删除位置越界。
                j = p  # @- 把右侧计算结果保存到 j。
                while j + 1 < n:  # @17
                    a[j] = a[j + 1]  # @18
                    j += 1  # @- 更新 j，供下一步使用。
                n -= 1  # @20
            elif c == 'find':  # @21
                target = int(op[1])  # @22
                found = -1  # @23
                for j in range(n):  # @24
                    if a[j] == target:  # @25
                        found = j  # @26
                        break  # @27
            elif c == 'reverse':  # @30
                l = 0  # @- 把右侧计算结果保存到 l。
                r = n - 1  # @- 把右侧计算结果保存到 r。
                while l < r:  # @31
                    tmp = a[l]  # @32
                    a[l] = a[r]  # @33
                    a[r] = tmp  # @34
                    l += 1  # @- 更新 l，供下一步使用。
                    r -= 1  # @- 更新 r，供下一步使用。
            else:  # @36
                if not c == 'head' and not c == 'tail' and not c == 'insert':  # @37
                    raise ValueError('未知命令')  # @- 输入校验未通过，未知命令。
                p = 0 if c == 'head' else n if c == 'tail' else int(op[1])  # @38
                value = int(op[len(op) - 1])  # @39
                if p < 0 or p > n or n == 64:  # @40
                    raise ValueError('插入位置越界或数组已满')  # @- 输入校验未通过，插入位置越界或数组已满。
                for j in range(n, p, -1):  # @41
                    a[j] = a[j - 1]  # @42
                a[p] = value  # @44
                n += 1  # @45
        return a[:n]  # @48
# %%
def solve(data, s):
    return s.edit(data.initial(), data.operations())
