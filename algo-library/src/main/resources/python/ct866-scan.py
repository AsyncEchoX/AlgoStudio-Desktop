class Solution:  # @4 封装本题解法。
    def maxDistance(self, arrays: list[list[int]]) -> int:  # @5
        n = len(arrays)  # @6
        best = 0  # @7
        initial = arrays[0]  # @8
        lo = initial[0]  # @9
        hi = initial[-1]  # @10
        for i in range(1, n):  # @11
            row = arrays[i]  # @12
            first = row[0]  # @13
            last = row[-1]  # @14
            gap = max(last - lo, hi - first)  # @15
            best = max(best, gap)  # @16
            lo = min(lo, first)  # @17
            hi = max(hi, last)  # @18
        return best  # @20
# %%
def solve(data, s):
    n=data.range(data.num(),2,32)
    rows=[]
    for _ in range(n):
        a=data.ints()
        data.range(len(a),1,32)
        for v in a:
            data.range(v,-10000,10000)
        data.check(a==sorted(a),"每个数组应非递减。")
        rows.append(a)
    return s.maxDistance(rows)
