class Solution:  # @4 封装本题解法。
    def minHeightShelves(self, books: list[list[int]], shelfWidth: int) -> int:  # @5
        n = len(books)  # @6
        inf = 1000000000  # @7
        best = inf  # @8
        limit = 1 << (n - 1)  # @9
        for cuts in range(0, limit):  # @10
            width = 0  # @11
            height = 0  # @12
            sum = 0  # @13
            ok = True  # @14
            for i in range(0, n):  # @15
                width += books[i][0]  # @16
                if width > shelfWidth:  # @17
                    ok = False  # @18
                    break  # @19
                height = max(height, books[i][1])  # @21
                if i == n - 1 or (cuts & (1 << i)) != 0:  # @22
                    sum += height  # @23
                    width = 0  # @24
                    height = 0  # @25
            if ok:  # @28
                best = min(best, sum)  # @29
        return best  # @32
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,12)
    data.range(len(a[0]),2,2)
    for row in a:
        for v in row:
            data.range(v,1,1000)
    k = data.range(data.num(), 1, 1000)
    data.check(all(row[0]<=k for row in a),"单本书过厚。")
    return s.minHeightShelves(a, k)
