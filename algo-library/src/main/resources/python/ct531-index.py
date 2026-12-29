class Solution:  # @4 封装解法，每次处理一组独立输入。
    def pickMany(self, nums: list[int], targets: list[int], draws: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        q = len(targets)  # @7
        answer = [0] * (q)  # @8
        positions = {}  # @9
        for i in range(0, n):  # @10
            positions.setdefault(nums[i], []).append(i)  # @11
        for j in range(0, q):  # @13
            answer[j] = positions[targets[j]][draws[j]]  # @14
        return answer  # @16
# %%
def solve(data, s):
    a, targets, draws = data.ints(), data.ints(), data.ints()
    data.range(len(a), 1, 32)
    data.range(len(targets), 1, 16)
    data.check(len(targets) == len(draws), "每个查询都需要一个签号。")
    for t, d in zip(targets, draws):
        data.check(0 <= d < a.count(t), "目标值不存在或签号越界。")
    return s.pickMany(a, targets, draws)
