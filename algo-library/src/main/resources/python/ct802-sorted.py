class Solution:  # @4 封装解法，每次处理一组独立输入。
    def canConstruct(self, a: str, b: str) -> bool:  # @5
        m = len(a)  # @6
        n = len(b)  # @7
        need = list(a)  # @8
        need.sort()  # @9
        have = list(b)  # @10
        have.sort()  # @11
        i = 0  # @12
        for j in range(0, n):  # @13
            if i < m and need[i] == have[j]:  # @14
                i += 1  # @15
        return i == m  # @18
# %%
def solve(data, s):
    a,b=data.line(),data.line()
    data.check(re.fullmatch("[a-z]{1,48}",a) and re.fullmatch("[a-z]{1,48}",b),"需要两行小写字母。")
    return s.canConstruct(a,b)
