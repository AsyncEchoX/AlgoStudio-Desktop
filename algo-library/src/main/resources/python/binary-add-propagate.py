class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def addBinary(self, a: str, b: str) -> str:  # @5
        n = max(len(a), len(b))  # @6
        out = ['\0'] * (n + 1)  # @7
        out[0] = '0'  # @8
        zero = 0  # @9
        for p in range(1, n + 1):  # @10
            i = p - 1 - (n - len(a))  # @11
            j = p - 1 - (n - len(b))  # @12
            first = ord(a[i]) - ord('0') if i >= 0 else 0  # @13
            second = ord(b[j]) - ord('0') if j >= 0 else 0  # @14
            value = first + second  # @15
            if value == 2:  # @16
                out[zero] = '1'  # @17
                for k in range(zero + 1, p):  # @18
                    out[k] = '0'  # @19
            out[p] = chr(ord('0') + value % 2)  # @22
            if value != 1:  # @23
                zero = p  # @24
        answer = ''.join(out)  # @27
        if answer[0] == '0':  # @28
            return answer[1:]  # @29
        return answer  # @31
# %%
def solve(data, s):
    a = data.line()
    b = data.line()
    data.check(1 <= len(a) and len(a) <= 64, "a 长度应在 1 到 64 之间。")
    for symbol in a:
        data.check(symbol in "01", "请对照题目限定的字符范围输入。")
    data.check(len(a) == 1 or a[0] != '0', "请去掉前导零。")
    data.check(1 <= len(b) and len(b) <= 64, "b 长度应在 1 到 64 之间。")
    for symbol in b:
        data.check(symbol in "01", "请对照题目限定的字符范围输入。")
    data.check(len(b) == 1 or b[0] != '0', "请去掉前导零。")
    return s.addBinary(a, b)
