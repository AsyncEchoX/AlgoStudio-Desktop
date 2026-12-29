class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:  # @5
        freq = {}  # @6
        order = []  # @7
        for num in nums:  # @8
            if num not in freq:  # @9
                order.append(num)  # @10
            freq[num] = freq.get(num, 0) + 1  # @12
        ans = []  # @14
        for step in range(k):  # @15
            winner = order[0]  # @16
            for num in order:  # @17
                if freq[num] > freq[winner]:  # @18
                    winner = num  # @19
            ans.append(winner)  # @22
            freq[winner] = 0  # @23
        return ans  # @25
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    seen = set()
    for value in nums:
        seen.add(value)
    data.check(0 <= k and k <= len(seen), "k 超过不同值个数。")
    return s.topKFrequent(nums, k)
