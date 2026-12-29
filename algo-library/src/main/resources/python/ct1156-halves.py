class Solution:  # @4 封装本题解法。
    def tallestBillboard(self, rods: list[int]) -> int:  # @5
        n = len(rods)  # @6
        sum = 0  # @7
        for i in range(0, n):  # @8
            sum += rods[i]  # @9
        width = 2 * sum + 1  # @11
        table = [[0] * (width) for _ in range(2)]  # @12
        mid = n // 2  # @13
        for part in range(0, 2):  # @14
            for j in range(0, width):  # @15
                table[part][j] = -1  # @16
            l = 0  # @18
            r = mid  # @19
            if part == 1:  # @20
                l = mid  # @21
                r = n  # @22
            size = 1  # @24
            for i in range(l, r):  # @25
                size *= 3  # @26
            for code in range(0, size):  # @28
                state = code  # @29
                left = 0  # @30
                right = 0  # @31
                for i in range(l, r):  # @32
                    choice = state % 3  # @33
                    state //= 3  # @34
                    if choice == 1:  # @35
                        left += rods[i]  # @36
                    if choice == 2:  # @38
                        right += rods[i]  # @39
                index = sum + left - right  # @42
                table[part][index] = max(table[part][index], left)  # @43
        best = 0  # @46
        for d in range(-sum, sum + 1):  # @47
            a = table[0][sum + d]  # @48
            b = table[1][sum - d]  # @49
            if a >= 0 and b >= 0:  # @50
                best = max(best, a + b)  # @51
        return best  # @54
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,14)
    for z in a:
        data.range(z,1,1000)
    data.check(sum(a)<=5000,"总长度不超过五千。")
    return s.tallestBillboard(a)
