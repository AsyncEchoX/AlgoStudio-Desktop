class Solution:  # @4 封装本题解法。
    def maxLength(self,words):  # @5
        states = []  # @6
        states.append(0)  # @7
        best = 0  # @8
        for word in words:  # @9
            mask = 0  # @10
            for c in word:  # @11
                bit = 1<<(ord(c)-ord("a"))  # @12
                if mask & bit:  # @13
                    mask = 0  # @14
                    break  # @15
                mask |= bit  # @17
            if mask:  # @19
                limit = len(states)  # @20
                for i in range(limit):  # @21
                    old = states[i]  # @22
                    if not (old & mask):  # @23
                        joined = old|mask  # @24
                        states.append(joined)  # @25
                        best = max(best,joined.bit_count())  # @26
        return best  # @31
# %%
def solve(data,s):
    a=data.words()
    data.check(1<=len(a)<=7,"课堂输入 1 至 7 个单词。")
    for x in a:
        data.check(1<=len(x)<=12 and all("a"<=v<="z" for v in x),"每词 1 至 12 个小写字母。")
    return s.maxLength(a)
