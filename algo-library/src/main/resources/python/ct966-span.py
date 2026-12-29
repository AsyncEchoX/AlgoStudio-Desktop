class Solution:  # @4 封装本题解法。
    def uniqueLetterString(self,s):  # @5
        n = len(s)  # @6
        ans = 0  # @7
        left = [0]*n  # @8
        last = [0]*26  # @9
        last = [-1]*26  # @10
        for i in range(n):  # @11
            c = ord(s[i])-ord("A")  # @12
            left[i] = i-last[c]  # @13
            last[c] = i  # @14
        last = [n]*26  # @16
        for i in range(n-1,-1,-1):  # @17
            c = ord(s[i])-ord("A")  # @18
            right = last[c]-i  # @19
            ans += left[i]*right  # @20
            last[c] = i  # @21
        return ans  # @23
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=50 and all("A"<=v<="Z" for v in a),"请输入长度为 1 至 50 的大写字母串。")
    return s.uniqueLetterString(a)
