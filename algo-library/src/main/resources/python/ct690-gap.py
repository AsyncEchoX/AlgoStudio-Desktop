class Solution:  # @4 封装本题解法。
    def findSpecialInteger(self, arr: list[int]) -> int:  # @5
        n = len(arr)  # @6
        gap = n // 4  # @7
        for i in range(0, n - gap):  # @8
            j = i + gap  # @9
            if arr[i] == arr[j]:  # @10
                return arr[i]  # @11
        return -1  # @14
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,64)
    for z in a:
        data.range(z,0,100000)
    data.check(a==sorted(a) and sum(4*a.count(x)>len(a) for x in set(a))==1,"需要有序数组和唯一符合条件的值。")
    return s.findSpecialInteger(a)
