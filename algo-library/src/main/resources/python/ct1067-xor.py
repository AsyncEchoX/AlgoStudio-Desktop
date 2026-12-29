class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findTheDifference(self, s: str, t: str) -> str:  # @5
        n = len(s)  # @6
        value = 0  # @7
        for i in range(0, n):  # @8
            value ^= ord(s[i])  # @9
        for j in range(0, n + 1):  # @11
            value ^= ord(t[j])  # @12
        return chr(value)  # @14
# %%
def solve(data, s):
    a,b=data.line(),data.line()
    data.check(re.fullmatch("[a-z]{0,63}",a) and re.fullmatch("[a-z]+",b) and len(b)==len(a)+1,"小写串长度无效。")
    data.check(all(a.count(c)<=b.count(c) for c in set(a)),"缺少原有字母。")
    return s.findTheDifference(a,b)
