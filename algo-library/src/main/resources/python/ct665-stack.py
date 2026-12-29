class Solution:  # @4 封装本题解法。
    def splitIntoFibonacci(self, num: str) -> list[int]:  # @5
        n = len(num)  # @6
        path = [0] * (n)  # @7
        start = [0] * (n + 1)  # @8
        end = [0] * (n + 1)  # @9
        end[0] = 1  # @10
        depth = 0  # @11
        while depth >= 0:  # @12
            left = start[depth]  # @13
            right = end[depth]  # @14
            if left == n and depth >= 3:  # @15
                return path[:depth]  # @16
            stop = right > n or right - left > 10  # @18
            if stop or (right > left + 1 and num[left] == '0'):  # @19
                depth -= 1  # @20
            else:  # @21
                end[depth] += 1  # @22
                value = int(num[left:right])  # @23
                target = value  # @24
                if depth >= 2:  # @25
                    target = path[depth - 2] + path[depth - 1]  # @26
                if value > target or value > 2147483647:  # @28
                    depth -= 1  # @29
                else:  # @30
                    if value == target:  # @31
                        path[depth] = value  # @32
                        depth += 1  # @33
                        start[depth] = right  # @34
                        end[depth] = right + 1  # @35
        return []  # @40
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,36)
    data.check(all(ch in "0123456789" for ch in a),"请检查字符串字符。")
    return s.splitIntoFibonacci(a)
