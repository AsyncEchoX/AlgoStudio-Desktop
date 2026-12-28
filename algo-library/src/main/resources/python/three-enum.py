class Solution:  # @4 把解法和辅助方法放在同一类中。
    def threeSum(self, a: list[int]) -> list[list[int]]:  # @5
        ans = []  # @6
        a.sort()  # @7
        i = 0  # @- 下标从第一项开始，空输入会直接跳过循环。
        while i + 2 < len(a):  # @8
            if i > 0 and a[i] == a[i - 1]:  # @9
                i += 1  # @- 更新 i，供下一步使用。
                continue  # @- 跳过本轮剩余代码，进入下一轮。
            j = i + 1  # @- 仅检查 i 后面的位置，避免重复枚举。
            while j + 1 < len(a):  # @10
                if j > i + 1 and a[j] == a[j - 1]:  # @11
                    j += 1  # @- 更新 j，供下一步使用。
                    continue  # @- 跳过本轮剩余代码，进入下一轮。
                for k in range(j + 1, len(a)):  # @12
                    if k > j + 1 and a[k] == a[k - 1]:  # @13
                        continue  # @- 跳过本轮剩余代码，进入下一轮。
                    subtotal = a[i] + a[j] + a[k]  # @14
                    if subtotal == 0:  # @15
                        ans.append([a[i], a[j], a[k]])  # @16
                j += 1  # @- 更新 j，供下一步使用。
            i += 1  # @- 更新 i，供下一步使用。
        return ans  # @21
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 36, '三数之和演示最多 36 项')
    return s.threeSum(a)
