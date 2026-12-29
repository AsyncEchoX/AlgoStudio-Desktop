class Solution:  # @4 封装解法，每次处理一组独立输入。
    def canPlaceFlowers(self, bed: list[int], target: int) -> bool:  # @5
        n = len(bed)  # @6
        added = 0  # @7
        for i in range(0, n):  # @8
            left = i == 0 or bed[i - 1] == 0  # @9
            right = i == n - 1 or bed[i + 1] == 0  # @10
            if bed[i] == 0 and left and right:  # @11
                bed[i] = 1  # @12
                added += 1  # @13
        return added >= target  # @16
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=48,"数据尺寸无效。")
    for x in a: data.range(x,0,1)
    n=data.range(data.num(),0,48)
    data.check(n <= len(a),"新增数量超出花坛长度。")
    data.check(all(x+y<=1 for x,y in zip(a,a[1:])),"原花坛存在相邻花。")
    return s.canPlaceFlowers(a,n)
