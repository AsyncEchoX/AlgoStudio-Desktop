class Solution:  # @4 封装本题解法。
    def findLongestChain(self, pairs: list[list[int]]) -> int:  # @5
        n = len(pairs)  # @6
        a = pairs.copy()  # @7
        a.sort(key=lambda x: x[1])  # @8
        end = -1001  # @9
        count = 0  # @10
        for i in range(0, n):  # @11
            if a[i][0] > end:  # @12
                end = a[i][1]  # @13
                count += 1  # @14
        return count  # @17
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,40)
    data.range(len(a[0]),2,2)
    for row in a:
        for v in row:
            data.range(v,-1000,1000)
    for row in a: data.check(row[0]<row[1],"数对必须严格递增。")
    return s.findLongestChain(a)
