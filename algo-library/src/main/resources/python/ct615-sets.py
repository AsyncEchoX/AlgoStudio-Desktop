class Solution:  # @4 封装本题解法。
    def findMaxForm(self, strs: list[str], m: int, n: int) -> int:  # @5
        length = len(strs)  # @6
        zeros = [0] * (length)  # @7
        ones = [0] * (length)  # @8
        for i in range(0, length):  # @9
            w = strs[i]  # @10
            for j in range(0, len(w)):  # @11
                if w[j] == '0':  # @12
                    zeros[i] += 1  # @13
                else:  # @14
                    ones[i] += 1  # @15
        best = 0  # @19
        for mask in range(0, (1 << length)):  # @20
            z = 0  # @21
            o = 0  # @22
            for i in range(0, length):  # @23
                if (mask & (1 << i)) != 0:  # @24
                    z += zeros[i]  # @25
                    o += ones[i]  # @26
            fits = z <= m and o <= n  # @29
            if fits:  # @30
                best = max(best, mask.bit_count())  # @31
        return best  # @34
# %%
def solve(data, s):
    a = data.words()
    data.range(len(a),1,9)
    for w in a:
        data.range(len(w),1,10)
        data.check(all(ch in "01" for ch in w),"请检查单词字符。")
    b = data.range(data.num(),1,15)
    c = data.range(data.num(),1,15)
    return s.findMaxForm(a, b, c)
