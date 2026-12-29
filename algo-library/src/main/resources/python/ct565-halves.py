class Solution:  # @4 封装本题解法。
    def wiggleSort(self, nums: list[int]) -> None:  # @5
        a = nums.copy()  # @6
        n = len(a)  # @7
        low = (n + 1) // 2  # @8
        a.sort()  # @9
        for i in range(n):  # @10
            src = (low if i % 2 == 0 else n) - 1 - i // 2  # @11
            nums[i] = a[src]  # @12
        return  # @14
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,60)
    b = sorted(a)
    n = len(a)
    for i in range(n // 2):
        data.check(b[(n - 1) // 2 - i] < b[n - 1 - i], '无法满足严格摆动。')
    s.wiggleSort(a)
    return a
