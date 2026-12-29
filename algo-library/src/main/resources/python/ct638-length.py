class Solution:  # @4 封装本题解法。
    def combinationSum4(self, nums: list[int], target: int) -> int:  # @5
        n = len(nums)  # @6
        prev = [0] * (target + 1)  # @7
        prev[0] = 1  # @8
        total = 0  # @9
        for size in range(1, target + 1):  # @10
            next = [0] * (target + 1)  # @11
            for s in range(0, target):  # @12
                if prev[s] > 0:  # @13
                    for i in range(0, n):  # @14
                        value = s + nums[i]  # @15
                        if value <= target:  # @16
                            next[value] += prev[s]  # @17
            total += next[target]  # @22
            prev = next  # @23
        return total  # @25
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,8)
    for z in a:
        data.range(z,1,100)
    b = data.range(data.num(),1,25)
    data.check(len(set(a))==len(a),"候选数必须不同。")
    return s.combinationSum4(a, b)
