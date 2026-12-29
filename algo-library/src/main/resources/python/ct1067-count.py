class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findTheDifference(self, s: str, t: str) -> str:  # @5
        n = len(s)  # @6
        count = [0] * (26)  # @7
        for i in range(0, n):  # @8
            x = ord(s[i]) - 97  # @9
            count[x] += 1  # @10
        for j in range(0, n + 1):  # @12
            x = ord(t[j]) - 97  # @13
            if count[x] == 0:  # @14
                return t[j]  # @15
            count[x] -= 1  # @17
        return '-'  # @19
# %%
def solve(data, s):
    a,b=data.line(),data.line()
    data.check(re.fullmatch("[a-z]{0,63}",a) and re.fullmatch("[a-z]+",b) and len(b)==len(a)+1,"小写串长度无效。")
    data.check(all(a.count(c)<=b.count(c) for c in set(a)),"缺少原有字母。")
    return s.findTheDifference(a,b)
