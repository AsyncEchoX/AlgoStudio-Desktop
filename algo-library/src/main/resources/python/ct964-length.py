class Solution:  # @4 封装本题解法。
    def largestNumber(self, cost: list[int], target: int) -> str:  # @5
        digits = "123456789"  # @6
        length = [0] * (target + 1)  # @7
        length = [-1] * (target + 1)  # @8
        length[0] = 0  # @9
        for b in range(1, target + 1):  # @10
            for j in range(0, 9):  # @11
                prev = b - cost[j]  # @12
                if prev >= 0 and length[prev] >= 0:  # @13
                    length[b] = max(length[b], length[prev] + 1)  # @14
            size = length[b]  # @17
        if length[target] < 0:  # @19
            return "0"  # @20
        size = length[target]  # @22
        answer = [""] * size  # @23
        rest = target  # @24
        for i in range(0, size):  # @25
            for j in range(8, 0 - 1, -1):  # @26
                prev = rest - cost[j]  # @27
                if prev >= 0 and length[prev] == length[rest] - 1:  # @28
                    answer[i] = digits[j]  # @29
                    rest = prev  # @30
                    break  # @31
        return "".join(answer)  # @35
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),9,9)
    for z in a:
        data.range(z,1,5000)
    b = data.range(data.num(),1,160)
    return s.largestNumber(a, b)
