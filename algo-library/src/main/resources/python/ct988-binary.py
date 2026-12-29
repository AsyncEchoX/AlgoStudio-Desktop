class Solution:  # @4 封装解法，每次处理一组独立输入。
    def missingNumber(self, arr: list[int]) -> int:  # @5
        n = len(arr)  # @6
        step = (arr[n - 1] - arr[0]) // n  # @7
        if step == 0:  # @8
            return arr[0]  # @9
        lo = 1  # @11
        hi = n - 1  # @12
        while lo < hi:  # @13
            mid = (lo + hi) // 2  # @14
            expect = arr[0] + mid * step  # @15
            if arr[mid] == expect:  # @16
                lo = mid + 1  # @17
            else:  # @19
                hi = mid  # @20
        return arr[0] + lo * step  # @23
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
