class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def advantageCount(self, a: list[int], b: list[int]) -> list[int]:  # @5
        pool = []  # @6
        for x in a:  # @7
            pool.append(x)  # @8
        pool.sort()  # @10
        result = [0] * (len(a))  # @11
        for i in range(len(b)):  # @12
            low = 0  # @13
            high = len(pool)  # @14
            while low < high:  # @15
                mid = (low + high) // 2  # @16
                if pool[mid] <= b[i]:  # @17
                    low = mid + 1  # @18
                else:  # @19
                    high = mid  # @20
            pos = 0 if low == len(pool) else low  # @23
            result[i] = pool[pos]  # @24
            pool.pop(pos)  # @25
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
