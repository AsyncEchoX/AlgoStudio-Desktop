class Solution:  # @4 封装本题解法。
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:  # @5
        ans = []  # @6
        for mask in range(511, 0 - 1, -1):  # @7
            if mask.bit_count() == k:  # @8
                sum = 0  # @9
                path = []  # @10
                for x in range(1, 9 + 1):  # @11
                    if (mask & (1 << (9 - x))) != 0:  # @12
                        path.append(x)  # @13
                        sum += x  # @14
                if sum == n:  # @17
                    ans.append(path.copy())  # @18
        return ans  # @22
# %%
def solve(data, s):
    a = data.range(data.num(),2,9)
    b = data.range(data.num(),1,60)
    return s.combinationSum3(a, b)
