class Solution:  # @4 封装本题解法。
    def splitIntoFibonacci(self, num: str) -> list[int]:  # @5
        n = len(num)  # @6
        path = [0] * (n)  # @7
        for i in range(1, min(10, n - 2) + 1):  # @8
            if i > 1 and num[0] == '0':  # @9
                break  # @10
            a = int(num[:i])  # @12
            if a > 2147483647:  # @13
                break  # @14
            for j in range(i + 1, min(i + 10, n - 1) + 1):  # @16
                if j > i + 1 and num[i] == '0':  # @17
                    break  # @18
                b = int(num[i:j])  # @20
                if b > 2147483647:  # @21
                    break  # @22
                path[0] = a  # @24
                path[1] = b  # @25
                size = 2  # @26
                pos = j  # @27
                while pos < n:  # @28
                    sum = path[size - 2] + path[size - 1]  # @29
                    part = str(sum)  # @30
                    valid = sum <= 2147483647 and num.startswith(part, pos)  # @31
                    if not valid:  # @32
                        break  # @33
                    path[size] = sum  # @35
                    size += 1  # @36
                    pos += len(part)  # @37
                if pos == n:  # @39
                    return path[:size]  # @40
        return []  # @44
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,36)
    data.check(all(ch in "0123456789" for ch in a),"请检查字符串字符。")
    return s.splitIntoFibonacci(a)
