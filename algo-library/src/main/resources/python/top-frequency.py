class Solution:  # @4 把解法和辅助方法放在同一类中。
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:  # @5
        freq = {}  # @6
        for i in range(len(nums)):  # @7
            freq[nums[i]] = freq.get(nums[i], 0) + 1  # @8
        buckets = []  # @10
        for i in range(len(nums) + 1):  # @11
            buckets.append([])  # @- 将新元素追加到 buckets 末尾。
        for entry in freq.items():  # @12
            f = entry[1]  # @13
            buckets[f].append(entry[0])  # @14
        ans = [0] * k  # @16
        used = 0  # @17
        f = len(nums)  # @- 把右侧计算结果保存到 f。
        while f > 0 and used < k:  # @18
            for x in buckets[f]:  # @19
                ans[used] = x  # @20
                used += 1  # @- 更新 used，供下一步使用。
                if used == k:  # @21
                    break  # @- 结束当前循环，转到循环之后。
            f -= 1  # @- 更新 f，供下一步使用。
        return ans  # @24
# %%
def solve(data, s):
    a = data.ints()
    k = data.range(data.num(), 0, len(set(a)))
    return s.topKFrequent(a, k)
