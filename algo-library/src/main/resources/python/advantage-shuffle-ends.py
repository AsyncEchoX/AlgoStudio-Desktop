class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def advantageCount(self, a: list[int], b: list[int]) -> list[int]:  # @5
        n = len(a)  # @6
        a.sort()  # @7
        opponents = [[0] * 2 for _ in range(n)]  # @8
        for i in range(n):  # @9
            opponents[i][0] = b[i]  # @10
            opponents[i][1] = i  # @11
        opponents.sort(key=lambda row: row[0], reverse=True)  # @13
        left = 0  # @14
        right = n - 1  # @15
        result = [0] * n  # @16
        for pair in opponents:  # @17
            pos = pair[1]  # @18
            if a[right] > pair[0]:  # @19
                result[pos] = a[right]  # @20
                right -= 1  # @21
            else:  # @22
                result[pos] = a[left]  # @23
                left += 1  # @24
        return result  # @27
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    data.check(1 <= len(a) and len(a) <= 28, "a 长度应在 1 到 28 之间。")
    for item in a:
        data.check(0 <= item and item <= 1000000000, "a 每个值应在 0 至 1000000000 之间。")
    data.check(1 <= len(b) and len(b) <= 28, "b 长度应在 1 到 28 之间。")
    for item in b:
        data.check(0 <= item and item <= 1000000000, "b 每个值应在 0 至 1000000000 之间。")
    data.check(len(a) == len(b), "两列长度应当相等。")
    return s.advantageCount(a, b)
