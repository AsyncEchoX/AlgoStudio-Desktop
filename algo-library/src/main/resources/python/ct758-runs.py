class Solution:  # @4 封装本题解法。
    def countAndSay(self,n):  # @5
        digits = ['1']  # @6
        counts = [1]  # @7
        for t in range(1,n):  # @8
            next = []  # @9
            sizes = []  # @10
            for i in range(len(counts)):  # @11
                part = str(counts[i])+digits[i]  # @12
                for c in part:  # @13
                    last = len(next)-1  # @14
                    if last>=0 and next[last]==c:  # @15
                        sizes[last] += 1  # @16
                    else:  # @17
                        next.append(c)  # @18
                        sizes.append(1)  # @19
            digits = next  # @23
            counts = sizes  # @24
        out = []  # @26
        for i in range(len(counts)):  # @27
            out.append(digits[i]*counts[i])  # @28
        return "".join(out)  # @30
# %%
def solve(data,s):
    return s.countAndSay(data.range(data.num(),1,12))
