class Solution:  # @4 把解法和辅助方法放在同一类中。
    def majorityElement(self, a: list[int]) -> int:  # @5
        count = {}  # @6
        for i in range(len(a)):  # @7
            x = a[i]  # @8
            freq = count.get(x, 0) + 1  # @9
            count[x] = freq  # @10
            if freq > len(a) // 2:  # @11
                return x  # @12
        raise ValueError('不存在多数元素')  # @15
# %%
def solve(data, s):
    a = data.ints()
    freq = {}
    for x in a:
        freq[x] = freq.get(x, 0) + 1
    data.check(any(n > len(a) // 2 for n in freq.values()), '输入中必须有一个数字出现次数严格超过一半')
    return s.majorityElement(a)
