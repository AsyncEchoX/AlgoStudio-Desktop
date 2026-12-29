class Solution:  # @4 封装本题解法。
    def strongPasswordChecker(self, password: str) -> int:  # @5
        n = len(password)  # @6
        lower = False  # @7
        upper = False  # @8
        digit = False  # @9
        for i in range(0, n):  # @10
            c = password[i]  # @11
            lower = lower or ('a' <= c and c <= 'z')  # @12
            upper = upper or ('A' <= c and c <= 'Z')  # @13
            digit = digit or ('0' <= c and c <= '9')  # @14
        missing = 3 - lower - upper - digit  # @16
        if n < 6:  # @17
            return max(6 - n, missing)  # @18
        remove = max(n - 20, 0)  # @20
        dp = [0] * (remove + 1)  # @21
        i = 0  # @22
        while i < n:  # @23
            end = i + 1  # @24
            while end < n and password[end] == password[i]:  # @25
                end += 1  # @26
            width = end - i  # @28
            if width >= 3:  # @29
                for b in range(remove, 0 - 1, -1):  # @30
                    best = n  # @31
                    for d in range(0, min(b, width - 2) + 1):  # @32
                        cost = (width - d) // 3  # @33
                        best = min(best, dp[b - d] + cost)  # @34
                    dp[b] = best  # @36
            i = end  # @39
        return remove + max(missing, dp[remove])  # @41
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,50)
    data.check(all(ch in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.!" for ch in a),"请检查字符串字符。")
    return s.strongPasswordChecker(a)
