class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minSwapsCouples(self, row: list[int]) -> int:  # @5
        n = len(row)  # @6
        ans = 0  # @7
        pairs = n // 2  # @8
        group = [0] * (pairs)  # @9
        for i in range(0, pairs):  # @10
            group[i] = i  # @11
        for i in range(0, pairs):  # @13
            a = group[row[2 * i] // 2]  # @14
            b = group[row[2 * i + 1] // 2]  # @15
            if a != b:  # @16
                for j in range(0, pairs):  # @17
                    if group[j] == b:  # @18
                        group[j] = a  # @19
                ans += 1  # @22
        return ans  # @25
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=2 and len(a)<=40,"数据尺寸无效。")
    for x in a: data.range(x,0,39)
    data.check(len(a)%2==0 and sorted(a)==list(range(len(a))),"需要偶数长度的合法排列。")
    return s.minSwapsCouples(a)
