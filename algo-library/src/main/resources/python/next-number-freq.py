class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def nextGreaterElement(self, n: int) -> int:  # @5
        text = str(n)  # @6
        counts = [0] * 10  # @7
        for i in range(len(text) - 1, -1, -1):  # @8
            current = int(text[i])  # @9
            counts[current] += 1  # @10
            for x in range(current + 1, 10):  # @11
                if counts[x] == 0:  # @12
                    continue  # @13
                counts[x] -= 1  # @15
                prefix = text[:i] + str(x)  # @16
                value = int(prefix)  # @17
                for y in range(10):  # @18
                    for j in range(counts[y]):  # @19
                        value = value * 10 + y  # @20
                if value > 2147483647:  # @23
                    return -1  # @24
                return value  # @26
        return -1  # @29
# %%
def solve(data, s):
    n = data.num()
    data.check(n > 0, "请输入正整数。")
    return s.nextGreaterElement(n)
