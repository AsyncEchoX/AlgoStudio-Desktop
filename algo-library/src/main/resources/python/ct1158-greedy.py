class Solution:  # @4 封装本题解法。
    def longestDecomposition(self, text: str) -> int:  # @5
        n = len(text)  # @6
        l = 0  # @7
        r = n  # @8
        count = 0  # @9
        while l < r:  # @10
            size = 1  # @11
            found = False  # @12
            while 2 * size <= r - l and found == False:  # @13
                j = 0  # @14
                while j < size and text[l + j] == text[r - size + j]:  # @15
                    j += 1  # @16
                found = j == size  # @18
                if found == False:  # @19
                    size += 1  # @20
            if found:  # @23
                l += size  # @24
                r -= size  # @25
                count += 2  # @26
            else:  # @27
                count += 1  # @28
                l = r  # @29
        return count  # @32
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,80)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    return s.longestDecomposition(a)
