class Solution:  # @4 封装解法，每次处理一组独立输入。
    def canConstruct(self, a: str, b: str) -> bool:  # @5
        m = len(a)  # @6
        n = len(b)  # @7
        stock = [0] * (26)  # @8
        for j in range(0, n):  # @9
            idx = ord(b[j]) - ord('a')  # @10
            stock[idx] += 1  # @11
        for i in range(0, m):  # @13
            idx = ord(a[i]) - ord('a')  # @14
            stock[idx] -= 1  # @15
            if stock[idx] < 0:  # @16
                return False  # @17
        return True  # @20
# %%
def solve(data, s):
    a,b=data.line(),data.line()
    data.check(re.fullmatch("[a-z]{1,48}",a) and re.fullmatch("[a-z]{1,48}",b),"需要两行小写字母。")
    return s.canConstruct(a,b)
