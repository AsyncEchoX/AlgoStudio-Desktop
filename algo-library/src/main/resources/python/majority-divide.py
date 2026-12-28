class Solution:  # @4 把解法和辅助方法放在同一类中。
    def majorityElement(self, a: list[int]) -> int:  # @5
        answer = self.choose(a, 0, len(a))  # @6
        return answer  # @7

    def choose(self, a: list[int], lo: int, hi: int) -> int:  # @9
        if hi - lo == 1:  # @10
            return a[lo]  # @11
        mid = lo + (hi - lo) // 2  # @13
        x = self.choose(a, lo, mid)  # @14
        y = self.choose(a, mid, hi)  # @15
        if x == y:  # @16
            return x  # @17
        cx, cy = 0, 0  # @19
        for i in range(lo, hi):  # @20
            cx += 1 if a[i] == x else 0  # @21
            cy += 1 if a[i] == y else 0  # @22
        return x if cx >= cy else y  # @24
# %%
def solve(data, s):
    a = data.ints()
    freq = {}
    for x in a:
        freq[x] = freq.get(x, 0) + 1
    data.check(any(n > len(a) // 2 for n in freq.values()), '输入中必须有一个数字出现次数严格超过一半')
    return s.majorityElement(a)
