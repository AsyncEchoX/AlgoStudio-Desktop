class Solution:  # @4 把解法和辅助方法放在同一类中。
    def search(self, a: list[int], target: int) -> int:  # @5
        for i in range(len(a)):  # @6
            if a[i] == target:  # @7
                return i  # @8
        return -1  # @11
# %%
def solve(data, s):
    a = data.ints()
    drops = 0
    for i in range(len(a)):
        next = a[(i + 1) % len(a)]
        if a[i] > next:
            drops += 1
        data.check(len(a) <= 1 or a[i] != next, '旋转数组要求互异元素')
    data.check(drops <= 1, '请提供严格递增数组的一次旋转')
    return s.search(a, data.num())
