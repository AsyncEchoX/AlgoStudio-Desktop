class Solution:  # @4 把解法和辅助方法放在同一类中。
    def largestNumber(self, nums: list[int]) -> str:  # @5
        n = len(nums)  # @6
        parts = [None] * n  # @7
        tmp = [None] * n  # @8
        for i in range(n):  # @9
            parts[i] = str(nums[i])  # @10
        w = 1  # @- 把右侧计算结果保存到 w。
        while w < n:  # @12
            for l in range(0, n, 2 * w):  # @13
                mid, end = min(l + w, n), min(l + 2 * w, n)  # @14
                i, j = l, mid  # @15
                for k in range(l, end):  # @16
                    takeLeft = j == end  # @17
                    if i < mid and j < end:  # @18
                        ab = parts[i] + parts[j]  # @19
                        ba = parts[j] + parts[i]  # @20
                        takeLeft = (ab > ba) - (ab < ba) >= 0  # @21
                    tmp[k] = parts[i] if takeLeft else parts[j]  # @23
                    if takeLeft:  # @- 判断 takeLeft，成立时执行下方缩进语句。
                        i += 1  # @- 更新 i，供下一步使用。
                    else:  # @- 前面的条件都不成立时，进入这个分支。
                        j += 1  # @- 更新 j，供下一步使用。
            old = parts  # @26
            parts = tmp  # @27
            tmp = old  # @28
            w *= 2  # @- 每轮把归并段的宽度翻倍。
        if parts[0] == '0':  # @30
            return '0'  # @31
        ans = []  # @33
        for part in parts:  # @34
            ans.append(part)  # @35
        return ''.join(ans)  # @37
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) >= 1 and len(a) <= 100, '输入 1 到 100 个整数')
    for x in a:
        data.range(x, 0, 1000000000)
    return s.largestNumber(a)
