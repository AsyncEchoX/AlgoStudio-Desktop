class Solution:  # @4 封装解法，每次处理一组独立输入。
    def pickMany(self, nums: list[int], targets: list[int], draws: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        q = len(targets)  # @7
        answer = [0] * (q)  # @8
        for j in range(0, q):  # @9
            remain = draws[j]  # @10
            for i in range(0, n):  # @11
                if nums[i] == targets[j]:  # @12
                    if remain == 0:  # @13
                        answer[j] = i  # @14
                        break  # @15
                    remain -= 1  # @17
        return answer  # @21
# %%
def solve(data, s):
    a, targets, draws = data.ints(), data.ints(), data.ints()
    data.range(len(a), 1, 32)
    data.range(len(targets), 1, 16)
    data.check(len(targets) == len(draws), "每个查询都需要一个签号。")
    for t, d in zip(targets, draws):
        data.check(0 <= d < a.count(t), "目标值不存在或签号越界。")
    return s.pickMany(a, targets, draws)
