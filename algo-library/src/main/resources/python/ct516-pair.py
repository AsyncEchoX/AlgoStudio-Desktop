class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numRescueBoats(self, people: list[int], limit: int) -> int:  # @5
        boats = 0  # @6
        weights = people.copy()  # @7
        weights.sort()  # @8
        left = 0  # @9
        right = len(weights) - 1  # @10
        while left <= right:  # @11
            if left < right and weights[left] + weights[right] <= limit:  # @12
                left += 1  # @13
            right -= 1  # @15
            boats += 1  # @16
        return boats  # @18
# %%
def solve(data, s):
    people = data.ints()
    limit = data.range(data.num(), 1, 100)
    data.range(len(people), 1, 48)
    for x in people:
        data.range(x, 1, limit)
    return s.numRescueBoats(people, limit)
