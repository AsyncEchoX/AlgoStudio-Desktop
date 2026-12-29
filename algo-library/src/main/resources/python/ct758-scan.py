class Solution:  # @4 封装本题解法。
    def countAndSay(self,n):  # @5
        s = "1"  # @6
        for t in range(1,n):  # @7
            out = []  # @8
            i = 0  # @9
            while i<len(s):  # @10
                j = i+1  # @11
                while j<len(s) and s[j]==s[i]:  # @12
                    j += 1  # @13
                out.append(str(j-i)+s[i])  # @15
                i = j  # @16
            s = "".join(out)  # @18
        return s  # @20
# %%
def solve(data,s):
    return s.countAndSay(data.range(data.num(),1,12))
