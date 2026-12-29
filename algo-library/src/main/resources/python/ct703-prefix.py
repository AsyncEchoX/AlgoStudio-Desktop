class Solution:  # @4 封装解法，每次处理一组独立输入。
    def breakfastNumber(self, staple: list[int], drinks: list[int], x: int) -> int:  # @5
        n = len(drinks)  # @6
        total = 0  # @7
        freq = [0] * (101)  # @8
        for i in range(0, n):  # @9
            freq[drinks[i]] += 1  # @10
        for p in range(1, 101):  # @12
            freq[p] += freq[p - 1]  # @13
        for price in staple:  # @15
            limit = max(0, min(100, x - price))  # @16
            total = (total + freq[limit]) % 1000000007  # @17
        return total  # @19
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=32,"数据尺寸无效。")
    for x in a: data.range(x,1,100)
    b=data.ints()
    data.check(len(b)>=1 and len(b)<=32,"数据尺寸无效。")
    for x in b: data.range(x,1,100)
    x=data.range(data.num(),1,200)
    return s.breakfastNumber(a,b,x)
