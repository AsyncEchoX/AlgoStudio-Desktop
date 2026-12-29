class Solution:  # @4 封装本题解法。
    def largestTimeFromDigits(self, a: list[int]) -> str:  # @5
        digits = a.copy()  # @6
        digits.sort()  # @7
        for tick in range(1439, -1, -1):  # @8
            h, m = divmod(tick, 60)  # @9
            need = [h // 10, h % 10, m // 10, m % 10]  # @10
            need.sort()  # @11
            if digits == need:  # @12
                return f"{h:02d}:{m:02d}"  # @13
        return ""  # @16
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),4,4)
    for x in a:
        data.range(x,0,9)
    return s.largestTimeFromDigits(a)
