class Solution:  # @4 封装解法，每次处理一组独立输入。
    def canPlaceFlowers(self, bed: list[int], target: int) -> bool:  # @5
        n = len(bed)  # @6
        added = 0  # @7
        last = -1  # @8
        for i in range(0, n + 1):  # @9
            if i == n or bed[i] == 1:  # @10
                free = i - last - 1  # @11
                if last >= 0:  # @12
                    free -= 1  # @13
                if i < n:  # @15
                    free -= 1  # @16
                free = max(0, free)  # @18
                added += (free + 1) // 2  # @19
                last = i  # @20
        return added >= target  # @23
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=48,"数据尺寸无效。")
    for x in a: data.range(x,0,1)
    n=data.range(data.num(),0,48)
    data.check(n <= len(a),"新增数量超出花坛长度。")
    data.check(all(x+y<=1 for x,y in zip(a,a[1:])),"原花坛存在相邻花。")
    return s.canPlaceFlowers(a,n)
