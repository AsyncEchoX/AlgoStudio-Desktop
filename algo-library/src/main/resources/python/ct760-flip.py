class Solution:  # @4 封装本题解法。
    def reverseWords(self,a):  # @5
        n = len(a)  # @6
        start = -1  # @7
        while start<n:  # @8
            end = n if start<0 else start  # @9
            while end<n and a[end]!=' ':  # @10
                end += 1  # @11
            l,r = max(start,0),end-1  # @13
            while l<r:  # @14
                t = a[l]  # @15
                a[l] = a[r]  # @16
                a[r] = t  # @17
                l += 1  # @18
                r -= 1  # @19
            start = 0 if start<0 else end+1  # @21
        return  # @23
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=80 and all(w.isascii() and w.isalnum() for w in a.split(" ")),"需要空格分隔的单词，最多 80 字符。")
    chars=list(a)
    s.reverseWords(chars)
    return "".join(chars)
