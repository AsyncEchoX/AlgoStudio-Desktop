class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def getPermutation(self, n: int, k: int) -> str:  # @5
        bit = [0] * (n + 1)  # @6
        ways = 1  # @7
        for i in range(1, n + 1):  # @8
            bit[i] = i & -i  # @9
            ways *= i  # @10
        index = k - 1  # @12
        answer = []  # @13
        for remain in range(n, 0, -1):  # @14
            ways = ways // remain  # @15
            skip = index // ways  # @16
            index %= ways  # @17
            pos = 0  # @18
            step = 1  # @19
            while step * 2 <= n:  # @20
                step *= 2  # @21
            while step > 0:  # @23
                nxt = pos + step  # @24
                if nxt <= n and bit[nxt] <= skip:  # @25
                    skip -= bit[nxt]  # @26
                    pos = nxt  # @27
                step = step // 2  # @29
            value = pos + 1  # @31
            answer.append(chr(48 + value))  # @32
            while value <= n:  # @33
                bit[value] -= 1  # @34
                value += value & -value  # @35
        return ''.join(answer)  # @38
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
