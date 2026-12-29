class Solution:  # @4 封装本题解法。
    def isStrobogrammatic(self, num: str) -> bool:  # @5
        n = len(num)  # @6
        table = "01????9?86"  # @7
        rotated = ["?"] * n  # @8
        for i in range(0, n):  # @9
            j = n - 1 - i  # @10
            digit = int(num[j])  # @11
            ch = table[digit]  # @12
            if ch == '?':  # @13
                return False  # @14
            rotated[i] = ch  # @16
        return num == "".join(rotated)  # @18
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,50)
    data.check(all(ch in "0123456789" for ch in a),"请检查字符串字符。")
    data.check(len(a)==1 or a[0]!="0","不能有前导零。")
    return s.isStrobogrammatic(a)
