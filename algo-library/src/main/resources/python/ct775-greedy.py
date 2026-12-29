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
        replace = 0  # @21
        one = 0  # @22
        two = 0  # @23
        i = 0  # @24
        while i < n:  # @25
            end = i + 1  # @26
            while end < n and password[end] == password[i]:  # @27
                end += 1  # @28
            width = end - i  # @30
            if width >= 3:  # @31
                replace += width // 3  # @32
                if width % 3 == 0:  # @33
                    one += 1  # @34
                if width % 3 == 1:  # @36
                    two += 1  # @37
            i = end  # @40
        use = min(remove, one)  # @42
        replace -= use  # @43
        rest = remove - use  # @44
        use = min(rest // 2, two)  # @45
        replace -= use  # @46
        rest -= 2 * use  # @47
        replace = max(0, replace - rest // 3)  # @48
        return remove + max(missing, replace)  # @49
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,50)
    data.check(all(ch in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.!" for ch in a),"请检查字符串字符。")
    return s.strongPasswordChecker(a)
