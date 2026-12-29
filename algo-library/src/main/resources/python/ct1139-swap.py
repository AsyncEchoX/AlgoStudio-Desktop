class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minSwapsCouples(self, row: list[int]) -> int:  # @5
        n = len(row)  # @6
        ans = 0  # @7
        pairs = n // 2  # @8
        pos = [0] * (n)  # @9
        for i in range(0, n):  # @10
            pos[row[i]] = i  # @11
        for g in range(0, pairs):  # @13
            i = 2 * g  # @14
            mate = row[i] ^ 1  # @15
            if row[i + 1] != mate:  # @16
                j = pos[mate]  # @17
                moved = row[i + 1]  # @18
                row[i + 1] = mate  # @19
                row[j] = moved  # @20
                pos[mate] = i + 1  # @21
                pos[moved] = j  # @22
                ans += 1  # @23
        return ans  # @26
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=2 and len(a)<=40,"数据尺寸无效。")
    for x in a: data.range(x,0,39)
    data.check(len(a)%2==0 and sorted(a)==list(range(len(a))),"需要偶数长度的合法排列。")
    return s.minSwapsCouples(a)
