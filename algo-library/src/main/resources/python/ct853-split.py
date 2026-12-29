class Solution:  # @4 封装本题解法。
    def minSumOfLengths(self, arr: list[int], target: int) -> int:  # @5
        n = len(arr)  # @6
        best = n + 1  # @7
        prefix = [0] * (n + 1)  # @8
        index = {}  # @9
        index[0] = 0  # @10
        for i in range(0, n):  # @11
            prefix[i + 1] = prefix[i] + arr[i]  # @12
            index[prefix[i + 1]] = i + 1  # @13
        pre = [0] * (n + 1)  # @15
        suf = [0] * (n + 1)  # @16
        pre[0] = n + 1  # @17
        suf[n] = n + 1  # @18
        for i in range(1, n + 1):  # @19
            start = index.get(prefix[i] - target, -1)  # @20
            pre[i] = pre[i - 1]  # @21
            if start >= 0:  # @22
                pre[i] = min(pre[i], i - start)  # @23
        for i in range(n - 1, 0 - 1, -1):  # @26
            end = index.get(prefix[i] + target, -1)  # @27
            suf[i] = suf[i + 1]  # @28
            if end >= 0:  # @29
                suf[i] = min(suf[i], end - i)  # @30
            best = min(best, pre[i] + suf[i])  # @32
        if best > n:  # @34
            return -1  # @35
        return best  # @37
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,1,1000)
    b = data.range(data.num(),1,100000000)
    return s.minSumOfLengths(a, b)
