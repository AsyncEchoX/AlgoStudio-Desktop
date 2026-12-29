class Solution:  # @4 封装解法，每次处理一组独立输入。
    def minInteger(self, s: str, k: int) -> str:  # @5
        n = len(s)  # @6
        a = list(s)  # @7
        for i in range(0, n):  # @8
            p = i  # @9
            right = min(n, i + k + 1)  # @10
            for j in range(i + 1, right):  # @11
                if a[j] < a[p]:  # @12
                    p = j  # @13
            while p > i:  # @16
                t = a[p]  # @17
                a[p] = a[p - 1]  # @18
                a[p - 1] = t  # @19
                p -= 1  # @20
                k -= 1  # @21
        return "".join(a)  # @24
# %%
def solve(data, s):
    t=data.line()
    data.check(re.fullmatch("[1-9][0-9]{0,23}",t),"输入数字串无效。")
    return s.minInteger(t,data.range(data.num(),0,1000000000))
