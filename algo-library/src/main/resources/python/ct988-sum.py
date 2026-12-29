class Solution:  # @4 封装解法，每次处理一组独立输入。
    def missingNumber(self, arr: list[int]) -> int:  # @5
        n = len(arr)  # @6
        pair = arr[0] + arr[n - 1]  # @7
        rest = pair * (n + 1) // 2  # @8
        for x in arr:  # @9
            rest -= x  # @10
        return rest  # @12
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=3 and len(a)<=40,"数据尺寸无效。")
    for x in a: data.range(x,-2147483648,2147483647)
    n=len(a);gap=a[-1]-a[0]
    data.check(gap % n == 0,"原数列需要整数公差。")
    step=gap//n;twice=0
    for x,y in zip(a,a[1:]):
        data.check(y-x in (step,2*step),"相邻差无效。")
        twice+=y-x!=step
    data.check(step == 0 or twice == 1,"缺失项必须在内部。")
    return s.missingNumber(a)
