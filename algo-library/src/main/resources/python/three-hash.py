class Solution:  # @4 把解法和辅助方法放在同一类中。
    def threeSum(self, a: list[int]) -> list[list[int]]:  # @5
        ans = []  # @6
        a.sort()  # @7
        i = 0  # @- 下标从第一项开始，空输入会直接跳过循环。
        while i + 2 < len(a):  # @8
            if i > 0 and a[i] == a[i - 1]:  # @9
                i += 1  # @- 更新 i，供下一步使用。
                continue  # @- 跳过本轮剩余代码，进入下一轮。
            freq = {}  # @10
            for k in range(i + 1, len(a)):  # @11
                freq[a[k]] = freq.get(a[k], 0) + 1  # @12
            j = i + 1  # @- 仅检查 i 后面的位置，避免重复枚举。
            while j + 1 < len(a):  # @14
                freq[a[j]] = freq.get(a[j], 0) - 1  # @15
                if j > i + 1 and a[j] == a[j - 1]:  # @16
                    j += 1  # @- 更新 j，供下一步使用。
                    continue  # @- 跳过本轮剩余代码，进入下一轮。
                need = -a[i] - a[j]  # @17 从 0 中减去已经选出的两个数，得到第三个数应有的值。
                if need >= (-2**31) and need <= (2**31 - 1) and freq.get(need, 0) > 0:  # @18
                    ans.append([a[i], a[j], need])  # @19
                j += 1  # @- 更新 j，供下一步使用。
            i += 1  # @- 更新 i，供下一步使用。
        return ans  # @23
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 36, '三数之和演示最多 36 项')
    return s.threeSum(a)
