class Solution:  # @4 把解法和辅助方法放在同一类中。
    def permute(self, a: list[int]) -> list[list[int]]:  # @5
        ans = []  # @6
        a.sort()  # @7
        while True:  # @8
            ans.append(list(a))  # @9
            i = len(a) - 2  # @10
            while i >= 0 and a[i] > a[i + 1]:  # @11
                i -= 1  # @- 更新 i，供下一步使用。
            if i < 0:  # @12
                break  # @- 结束当前循环，转到循环之后。
            j = len(a) - 1  # @13
            while a[j] < a[i]:  # @14
                j -= 1  # @- 更新 j，供下一步使用。
            v = a[i]  # @15
            a[i] = a[j]  # @16
            a[j] = v  # @17
            l = i + 1  # @- 把右侧计算结果保存到 l。
            r = len(a) - 1  # @- 把右侧计算结果保存到 r。
            while l < r:  # @18
                v = a[l]  # @19
                a[l] = a[r]  # @20
                a[r] = v  # @21
                l += 1  # @- 更新 l，供下一步使用。
                r -= 1  # @- 更新 r，供下一步使用。
        return ans  # @24
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 5 and len(set(a)) == len(a), '请提供至多 5 个互不相同的整数')
    return s.permute(a)
