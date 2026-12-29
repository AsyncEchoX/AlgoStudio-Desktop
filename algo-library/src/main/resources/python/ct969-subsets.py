class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findMaximizedCapital(self, k: int, w: int, profits: list[int], capital: list[int]) -> int:  # @5
        n = len(profits)  # @6
        size = 1 << n  # @7
        money = [0] * (size)  # @8
        money = [-1] * size  # @9
        money[0] = w  # @10
        best = w  # @11
        for mask in range(0, size):  # @12
            if money[mask] >= 0:  # @13
                best = max(best, money[mask])  # @14
                used = mask.bit_count()  # @15
                if used < k:  # @16
                    for i in range(0, n):  # @17
                        if (mask & (1 << i)) == 0 and capital[i] <= money[mask]:  # @18
                            next = mask | (1 << i)  # @19
                            money[next] = money[mask] + profits[i]  # @20
        return best  # @26
# %%
def solve(data, s):
    k=data.range(data.num(),0,100)
    w=data.range(data.num(),0,1000000000)
    p=data.ints()
    data.check(len(p)>=1 and len(p)<=9,"数据尺寸无效。")
    for x in p: data.range(x,0,10000)
    c=data.ints()
    data.check(len(c)>=1 and len(c)<=9,"数据尺寸无效。")
    for x in c: data.range(x,0,1000000000)
    data.check(len(p) == len(c),"项目门槛与利润数量必须相同。")
    return s.findMaximizedCapital(k,w,p,c)
