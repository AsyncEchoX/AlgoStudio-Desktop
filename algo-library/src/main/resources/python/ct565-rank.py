class Solution:  # @4 封装本题解法。
    def wiggleSort(self, nums: list[int]) -> None:  # @5
        a = nums.copy()  # @6
        n = len(a)  # @7
        low = (n + 1) // 2  # @8
        for i in range(n):  # @9
            rank = 0  # @10
            for j in range(n):  # @11
                if a[j] < a[i] or (a[j] == a[i] and j < i):  # @12
                    rank += 1  # @13
            dest = 2 * (low - 1 - rank) if rank < low else 2 * (n - 1 - rank) + 1  # @16
            nums[dest] = a[i]  # @17
        return  # @19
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
