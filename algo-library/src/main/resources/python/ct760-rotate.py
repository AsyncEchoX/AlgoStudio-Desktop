class Solution:  # @4 封装本题解法。
    def reverseWords(self,a):  # @5
        n = len(a)  # @6
        start = 0  # @7
        while start<n:  # @8
            p = n-1  # @9
            while p>start and a[p-1]!=' ':  # @10
                p -= 1  # @11
            if p==start:  # @13
                break  # @14
            for i in range(p,n+1):  # @16
                j = min(i,n-1)  # @17
                c = a[j]  # @18
                while j>start:  # @19
                    a[j] = a[j-1]  # @20
                    j -= 1  # @21
                a[start] = c  # @23
                start += 1  # @24
        return  # @27
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=80 and all(w.isascii() and w.isalnum() for w in a.split(" ")),"需要空格分隔的单词，最多 80 字符。")
    chars=list(a)
    s.reverseWords(chars)
    return "".join(chars)
