class Solution:  # @4 封装本题解法。
    def minMoves(self, nums: list[int], limit: int) -> int:  # @5
        n = len(nums)  # @6
        pairs = n // 2  # @7
        best = n  # @8
        for goal in range(2, 2 * limit + 1):  # @9
            cost = 0  # @10
            for i in range(0, pairs):  # @11
                x = nums[i]  # @12
                y = nums[n - 1 - i]  # @13
                if x + y != goal:  # @14
                    keepX = goal - x >= 1 and goal - x <= limit  # @15
                    keepY = goal - y >= 1 and goal - y <= limit  # @16
                    if keepX or keepY:  # @17
                        cost += 1  # @18
                    else:  # @19
                        cost += 2  # @20
            best = min(best, cost)  # @24
        return best  # @26
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),2,64)
    for z in a:
        data.range(z,1,64)
    b = data.range(data.num(),1,64)
    data.check(len(a)%2==0 and max(a)<=b,"请输入符合上限的偶数长度数组。")
    return s.minMoves(a, b)
