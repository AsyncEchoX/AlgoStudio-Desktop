class Solution:  # @4 把解法和辅助方法放在同一类中。
    def threeSum(self, a: list[int]) -> list[list[int]]:  # @5
        ans = []  # @6
        a.sort()  # @7
        i = 0  # @- 下标从第一项开始，空输入会直接跳过循环。
        while i + 2 < len(a):  # @8
            if i > 0 and a[i] == a[i - 1]:  # @9
                i += 1  # @- 更新 i，供下一步使用。
                continue  # @10
            l, r = i + 1, len(a) - 1  # @12
            while l < r:  # @13
                subtotal = a[i] + a[l] + a[r]  # @14 先求三个数的和，按和的正负决定移动哪一端。
                if subtotal < 0:  # @15
                    l += 1  # @16
                elif subtotal > 0:  # @17
                    r -= 1  # @18
                else:  # @19
                    ans.append([a[i], a[l], a[r]])  # @20
                    x, y = a[l], a[r]  # @21
                    while l < r and a[l] == x:  # @22
                        l += 1  # @- 更新 l，供下一步使用。
                    while l < r and a[r] == y:  # @23
                        r -= 1  # @- 更新 r，供下一步使用。
            i += 1  # @- 更新 i，供下一步使用。
        return ans  # @27
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 36, '三数之和演示最多 36 项')
    return s.threeSum(a)
