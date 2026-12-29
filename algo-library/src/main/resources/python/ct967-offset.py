class Solution:  # @4 封装本题解法。
    def isFlipedString(self,a,b):  # @5
        n = len(a)  # @6
        if n!=len(b):  # @7
            return False  # @8
        if n==0:  # @10
            return True  # @11
        for start in range(n):  # @13
            ok = True  # @14
            for i in range(n):  # @15
                j = (start+i)%n  # @16
                if a[j]!=b[i]:  # @17
                    ok = False  # @18
                    break  # @19
            if ok:  # @22
                return True  # @23
        return False  # @26
# %%
def solve(data,s):
    a=data.line()
    data.check(len(a)<=40 and all(32<=ord(c)<=126 for c in a),"请输入至多 40 个可打印 ASCII 字符。")
    b=data.line()
    data.check(len(b)<=40 and all(32<=ord(c)<=126 for c in b),"请输入至多 40 个可打印 ASCII 字符。")
    return s.isFlipedString(a,b)
