class Solution:  # @4 封装本题解法。
    def bestSeqAtIndex(self, height: list[int], weight: list[int]) -> int:  # @5
        n = len(height)  # @6
        order = [0] * n  # @7
        for i in range(0, n):  # @8
            order[i] = i  # @9
        order.sort(key=lambda i: (height[i], -weight[i]))  # @11
        tails = [0] * (n)  # @12
        size = 0  # @13
        for p in range(0, n):  # @14
            i = order[p]  # @15
            lo = 0  # @16
            hi = size  # @17
            while lo < hi:  # @18
                mid = (lo + hi) // 2  # @19
                if tails[mid] < weight[i]:  # @20
                    lo = mid + 1  # @21
                else:  # @22
                    hi = mid  # @23
            tails[lo] = weight[i]  # @26
            if lo == size:  # @27
                size += 1  # @28
        return size  # @31
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,40)
    for z in a:
        data.range(z,1,1000000)
    b = data.ints()
    data.range(len(b),1,40)
    for z in b:
        data.range(z,1,1000000)
    data.check(len(a)==len(b),"身高和体重必须等长。")
    return s.bestSeqAtIndex(a, b)
