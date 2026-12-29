class Solution:  # @4 封装本题解法。
    def superPow(self, a: int, b: list[int]) -> int:  # @5
        n = len(b)  # @6
        base = a % 1337  # @7
        ans = 1  # @8
        power = [0] * (10)  # @9
        power[0] = 1  # @10
        for d in range(1, 10):  # @11
            power[d] = power[d - 1] * base % 1337  # @12
        for i in range(0, n):  # @14
            square = ans * ans % 1337  # @15
            fourth = square * square % 1337  # @16
            eighth = fourth * fourth % 1337  # @17
            tenth = eighth * square % 1337  # @18
            ans = tenth * power[b[i]] % 1337  # @19
        return ans  # @21
# %%
def solve(data, s):
    a = data.range(data.num(),1,2147483647)
    b = data.ints()
    data.range(len(b),1,40)
    for z in b:
        data.range(z,0,9)
    data.range(b[0],1,9)
    return s.superPow(a, b)
