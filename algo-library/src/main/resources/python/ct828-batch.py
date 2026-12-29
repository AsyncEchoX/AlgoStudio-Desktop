class Solution:  # @4 封装本题解法。
    def profitableSchemes(self, n: int, minProfit: int, group: list[int], profit: list[int]) -> int:  # @5
        mod = 1000000007  # @6
        m = len(group)  # @7
        freq = {}  # @8
        for i in range(0, m):  # @9
            key = group[i] * 101 + profit[i]  # @10
            freq[key] = freq.get(key, 0) + 1  # @11
        ways = [[0] * (minProfit + 1) for _ in range(n + 1)]  # @13
        ways[0][0] = 1  # @14
        for key in sorted(freq):  # @15
            count = freq[key]  # @16
            cost = key // 101  # @17
            gain = key % 101  # @18
            choose = [0] * (count + 1)  # @19
            choose[0] = 1  # @20
            for i in range(1, count + 1):  # @21
                for k in range(i, 0, -1):  # @22
                    choose[k] = (choose[k] + choose[k - 1]) % mod  # @23
            next = [[0] * (minProfit + 1) for _ in range(n + 1)]  # @26
            for k in range(0, count + 1):  # @27
                people = k * cost  # @28
                for u in range(0, n - people + 1):  # @29
                    for p in range(0, minProfit + 1):  # @30
                        earned = min(minProfit, p + k * gain)  # @31
                        next[u + people][earned] = (next[u + people][earned] + ways[u][p] * choose[k]) % mod  # @32
            ways = next  # @36
        total = 0  # @38
        for u in range(0, n + 1):  # @39
            total = (total + ways[u][minProfit]) % mod  # @40
        return total  # @42
# %%
def solve(data, s):
    a = data.range(data.num(),1,100)
    b = data.range(data.num(),0,50)
    c = data.ints()
    data.range(len(c),1,40)
    for z in c:
        data.range(z,1,100)
    d = data.ints()
    data.range(len(d),1,40)
    for z in d:
        data.range(z,0,100)
    data.check(len(c)==len(d),"项目人数和利润应一一对应。")
    return s.profitableSchemes(a, b, c, d)
