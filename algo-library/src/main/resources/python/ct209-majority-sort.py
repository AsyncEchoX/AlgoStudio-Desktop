class Solution:  # @4 把解法和辅助方法放在同一类中。
    def majorityElement(self, a: list[int]) -> int:  # @5
        mid = len(a) // 2  # @6
        a.sort()  # @7
        return a[mid]  # @8
# %%
def solve(data, s):
    a = data.ints()
    freq = {}
    for x in a:
        freq[x] = freq.get(x, 0) + 1
    data.check(any(n > len(a) // 2 for n in freq.values()), '输入中必须有一个数字出现次数严格超过一半')
    return s.majorityElement(a)
