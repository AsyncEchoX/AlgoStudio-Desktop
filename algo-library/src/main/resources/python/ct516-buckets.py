class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numRescueBoats(self, people: list[int], limit: int) -> int:  # @5
        boats = 0  # @6
        freq = [0] * (limit + 1)  # @7
        for x in people:  # @8
            freq[x] += 1  # @9
        low = 1  # @11
        high = limit  # @12
        while low <= high:  # @13
            while low <= high and freq[low] == 0:  # @14
                low += 1  # @15
            while low <= high and freq[high] == 0:  # @17
                high -= 1  # @18
            if low > high:  # @20
                break  # @21
            freq[high] -= 1  # @23
            if freq[low] > 0 and low + high <= limit:  # @24
                freq[low] -= 1  # @25
            boats += 1  # @27
        return boats  # @29
# %%
def solve(data, s):
    people = data.ints()
    limit = data.range(data.num(), 1, 100)
    data.range(len(people), 1, 48)
    for x in people:
        data.range(x, 1, limit)
    return s.numRescueBoats(people, limit)
