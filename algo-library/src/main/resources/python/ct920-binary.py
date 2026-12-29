class Solution:  # @4 封装本题解法。
    def balancedString(self, s: str) -> int:  # @5
        n = len(s)  # @6
        letters = "QWER"  # @7
        quota = n // 4  # @8
        prefix = [[0] * (n + 1) for _ in range(4)]  # @9
        for c in range(0, 4):  # @10
            for i in range(0, n):  # @11
                prefix[c][i + 1] = prefix[c][i]  # @12
                if s[i] == letters[c]:  # @13
                    prefix[c][i + 1] += 1  # @14
        lo = 0  # @18
        hi = n  # @19
        while lo < hi:  # @20
            mid = (lo + hi) // 2  # @21
            ok = False  # @22
            for l in range(0, n - mid + 1):  # @23
                r = l + mid  # @24
                fits = True  # @25
                for c in range(0, 4):  # @26
                    outside = prefix[c][n] - prefix[c][r] + prefix[c][l]  # @27
                    if outside > quota:  # @28
                        fits = False  # @29
                if fits:  # @32
                    ok = True  # @33
                    break  # @34
            if ok:  # @37
                hi = mid  # @38
            else:  # @39
                lo = mid + 1  # @40
        return lo  # @43
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),4,64)
    data.check(all(ch in "QWER" for ch in a),"请检查字符串字符。")
    data.check(len(a)%4==0,"长度必须是四的倍数。")
    return s.balancedString(a)
