class Solution:  # @4 封装解法，每次处理一组独立输入。
    def nearestPalindromic(self, text: str) -> str:  # @5
        value = int(text)  # @6
        n = len(text)  # @7
        half = (n + 1) // 2  # @8
        prefix = int(text[:half])  # @9
        base = 1  # @10
        for i in range(1, n):  # @11
            base *= 10  # @12
        choices = [base-1,base*10+1]  # @14
        for p in range(prefix - 1, prefix + 2):  # @15
            left = str(p)  # @16
            if len(left) == half and p > 0:  # @17
                tail = left[:n//2][::-1]  # @18
                choices.append(int(left + tail))  # @19
        best = base - 1  # @22
        for x in choices:  # @23
            if x != value:  # @24
                gap = abs(x - value)  # @25
                if gap < abs(best - value) or (gap == abs(best - value) and x < best):  # @26
                    best = x  # @27
        return str(best)  # @31
# %%
def solve(data, s):
    t=data.line()
    data.check(re.fullmatch("[1-9][0-9]{0,17}",t),"需要至多十八位的正整数。")
    return s.nearestPalindromic(t)
