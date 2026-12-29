class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def getPermutation(self, n: int, k: int) -> str:  # @5
        choices = []  # @6
        size = 1  # @7
        for d in range(1, n + 1):  # @8
            choices.append(d)  # @9
            size *= d  # @10
        answer = []  # @12
        k -= 1  # @13
        while len(choices) > 0:  # @14
            size = size // len(choices)  # @15
            pos = k // size  # @16
            answer.append(chr(48 + choices[pos]))  # @17
            choices.pop(pos)  # @18
            k %= size  # @19
        return ''.join(answer)  # @21
# %%
def solve(data, s):
    n = data.num()
    k = data.num()
    data.check(1 <= n and n <= 9, "n 取值为 1 至 9。")
    perms = 1
    for z in range(1, n + 1):
        perms *= z
    data.check(1 <= k and k <= perms, "k 必须介于 1 与 n 的阶乘之间。")
    return s.getPermutation(n, k)
