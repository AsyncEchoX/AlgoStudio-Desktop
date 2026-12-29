class Solution:  # @4 封装解法，每次处理一组独立输入。
    def breakfastNumber(self, staple: list[int], drinks: list[int], x: int) -> int:  # @5
        n = len(drinks)  # @6
        total = 0  # @7
        staple.sort()  # @8
        drinks.sort()  # @9
        j = n - 1  # @10
        for price in staple:  # @11
            while j >= 0 and price + drinks[j] > x:  # @12
                j -= 1  # @13
            total = (total + j + 1) % 1000000007  # @15
        return total  # @17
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
