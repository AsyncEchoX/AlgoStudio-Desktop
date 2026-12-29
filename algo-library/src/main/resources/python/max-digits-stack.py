class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def maxNumber(self, a: list[int], b: list[int], k: int) -> list[int]:  # @5
        best = [0] * k  # @6
        for count in range(max(0, k - len(b)), min(k, len(a)) + 1):  # @7
            first = self.choose(a, count)  # @8
            second = self.choose(b, k - count)  # @9
            candidate = [0] * k  # @10
            i = 0  # @11
            j = 0  # @12
            for pos in range(k):  # @13
                take = self.greater(first, i, second, j)  # @14
                if take:  # @15
                    candidate[pos] = first[i]  # @16
                    i += 1  # @17
                else:  # @18
                    candidate[pos] = second[j]  # @19
                    j += 1  # @20
            improve = self.greater(candidate, 0, best, 0)  # @23
            if improve:  # @24
                best = candidate  # @25
        return best  # @28

    def choose(self, nums: list[int], size: int) -> list[int]:  # @31
        drop = len(nums) - size  # @32
        stack = []  # @33
        for digit in nums:  # @34
            while drop > 0 and len(stack) > 0 and stack[-1] < digit:  # @35
                stack.pop()  # @36
                drop -= 1  # @37
            stack.append(digit)  # @39
        out = [0] * size  # @41
        for i in range(size):  # @42
            out[i] = stack[i]  # @43
        return out  # @45

    def greater(self, a: list[int], i: int, b: list[int], j: int) -> bool:  # @48
        while i < len(a) and j < len(b) and a[i] == b[j]:  # @49
            i += 1  # @50
            j += 1  # @51
        return j == len(b) or i < len(a) and a[i] > b[j]  # @53
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    k = data.num()
    data.check(0 <= len(a) and len(a) <= 12, "a 长度应在 0 到 12 之间。")
    for item in a:
        data.check(0 <= item and item <= 9, "a 每个值应在 0 至 9 之间。")
    data.check(0 <= len(b) and len(b) <= 12, "b 长度应在 0 到 12 之间。")
    for item in b:
        data.check(0 <= item and item <= 9, "b 每个值应在 0 至 9 之间。")
    data.check(len(a) + len(b) <= 16 and (0 <= k and k <= len(a) + len(b)), "两列共至多 16 个数字，k 不能超出总长度。")
    return s.maxNumber(a, b, k)
