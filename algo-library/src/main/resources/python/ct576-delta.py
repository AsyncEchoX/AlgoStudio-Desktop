class Solution:  # @4 封装本题解法。
    def getHint(self, secret, guess):  # @5
        a = b = 0  # @6
        delta = [0] * 10  # @7
        for i in range(len(secret)):  # @8
            x = int(secret[i])  # @9
            y = int(guess[i])  # @10
            if x == y:  # @11
                a += 1  # @12
            else:  # @13
                if delta[x] < 0:  # @14
                    b += 1  # @15
                if delta[y] > 0:  # @17
                    b += 1  # @18
                delta[x] += 1  # @20
                delta[y] -= 1  # @21
        return f"{a}A{b}B"  # @24
# %%
def solve(data,s):
    a,b=data.line(),data.line()
    data.check(1<=len(a)<=40 and len(a)==len(b) and (a+b).isascii() and (a+b).isdigit(),"请输入等长数字串。")
    return s.getHint(a,b)
