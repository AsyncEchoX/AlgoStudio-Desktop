class Solution:  # @4 封装本题解法。
    def maxDistance(self, arrays: list[list[int]]) -> int:  # @5
        n = len(arrays)  # @6
        best = 0  # @7
        for i in range(0, n - 1):  # @8
            row = arrays[i]  # @9
            first = row[0]  # @10
            last = row[-1]  # @11
            for j in range(i + 1, n):  # @12
                other = arrays[j]  # @13
                low = other[0]  # @14
                high = other[-1]  # @15
                gap = max(last - low, high - first)  # @16
                best = max(best, gap)  # @17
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
