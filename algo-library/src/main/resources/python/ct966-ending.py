class Solution:  # @4 封装本题解法。
    def uniqueLetterString(self,s):  # @5
        n = len(s)  # @6
        ans = 0  # @7
        pos = [0]*26  # @8
        part = [0]*26  # @9
        ending = 0  # @10
        for i in range(n):  # @11
            c = ord(s[i])-ord("A")  # @12
            ending -= part[c]  # @13
            part[c] = i+1-pos[c]  # @14
            ending += part[c]  # @15
            pos[c] = i+1  # @16
            ans += ending  # @17
        return ans  # @19
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=50 and all("A"<=v<="Z" for v in a),"请输入长度为 1 至 50 的大写字母串。")
    return s.uniqueLetterString(a)
