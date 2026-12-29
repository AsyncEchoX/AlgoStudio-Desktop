class Solution:  # @4 封装本题解法。
    def largestMultipleOfThree(self, digits: list[int]) -> str:  # @5
        n = len(digits)  # @6
        count = [0] * (10)  # @7
        rem = 0  # @8
        for i in range(0, n):  # @9
            x = digits[i]  # @10
            count[x] += 1  # @11
            rem = (rem + x) % 3  # @12
        if rem != 0:  # @14
            kind = rem  # @15
            need = 1  # @16
            if count[rem] + count[rem + 3] + count[rem + 6] == 0:  # @17
                kind = 3 - rem  # @18
                need = 2  # @19
            for x in range(kind, 10, 3):  # @21
                while need > 0 and count[x] > 0:  # @22
                    count[x] -= 1  # @23
                    need -= 1  # @24
        ans = []  # @28
        for x in range(9, 0 - 1, -1):  # @29
            for i in range(0, count[x]):  # @30
                ans.append(str(x))  # @31
        if ans and ans[0] == '0':  # @34
            return "0"  # @35
        return "".join(ans)  # @37
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,18)
    for z in a:
        data.range(z,0,9)
    return s.largestMultipleOfThree(a)
