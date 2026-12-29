class Solution:  # @4 封装解法，每次处理一组独立输入。
    def fairCandySwap(self, alice: list[int], bob: list[int]) -> list[int]:  # @5
        sumA = sum(alice)  # @6
        sumB = sum(bob)  # @7
        best = 101  # @8
        other = 0  # @9
        for x in alice:  # @10
            for y in bob:  # @11
                if x < best and sumA - x + y == sumB - y + x:  # @12
                    best = x  # @13
                    other = y  # @14
        return [best,other]  # @18
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=18,"数据尺寸无效。")
    for x in a: data.range(x,1,100)
    b=data.ints()
    data.check(len(b)>=1 and len(b)<=18,"数据尺寸无效。")
    for x in b: data.range(x,1,100)
    d=sum(a)-sum(b)
    data.check(d!=0 and any(2*(u-v)==d for u in a for v in b),"需要可交换的不同总量。")
    return s.fairCandySwap(a,b)
