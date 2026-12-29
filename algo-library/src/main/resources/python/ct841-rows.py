class Solution:  # @4 封装本题解法。
    def numOfWays(self, n: int) -> int:  # @5
        mod = 1000000007  # @6
        colors = [[0] * (3) for _ in range(12)]  # @7
        count = 0  # @8
        for id in range(0, 27):  # @9
            x = id // 9  # @10
            y = id // 3 % 3  # @11
            z = id % 3  # @12
            if x != y and y != z:  # @13
                colors[count][0] = x  # @14
                colors[count][1] = y  # @15
                colors[count][2] = z  # @16
                count += 1  # @17
        ways = [0] * (count)  # @20
        ways = [1] * count  # @21
        for r in range(1, n):  # @22
            next = [0] * (count)  # @23
            for a in range(0, count):  # @24
                for b in range(0, count):  # @25
                    if colors[a][0] != colors[b][0] and colors[a][1] != colors[b][1] and colors[a][2] != colors[b][2]:  # @26
                        next[b] = (next[b] + ways[a]) % mod  # @27
            ways = next  # @31
        total = 0  # @33
        for i in range(0, count):  # @34
            total = (total + ways[i]) % mod  # @35
        return total  # @37
# %%
def solve(data, s):
    a = data.range(data.num(),1,5000)
    return s.numOfWays(a)
