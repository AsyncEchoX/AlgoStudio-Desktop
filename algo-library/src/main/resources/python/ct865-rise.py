class Solution:  # @4 封装本题解法。
    def minNumberOperations(self, target: list[int]) -> int:  # @5
        n = len(target)  # @6
        total = 0  # @7
        prev = 0  # @8
        for i in range(0, n):  # @9
            add = max(0, target[i] - prev)  # @10
            total += add  # @11
            prev = target[i]  # @12
        return total  # @14
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,1,100000)
    return s.minNumberOperations(a)
