class Solution:  # @4 封装本题解法。
    def largestTimeFromDigits(self, a: list[int]) -> str:  # @5
        best = -1  # @6
        for i in range(4):  # @7
            for j in range(4):  # @8
                if i == j:  # @9
                    continue  # @10
                hour = 10 * a[i] + a[j]  # @12
                for k in range(4):  # @13
                    if k == i or k == j:  # @14
                        continue  # @15
                    minute = 10 * a[k] + a[6 - i - j - k]  # @17
                    if hour < 24 and minute < 60:  # @18
                        best = max(best, 60 * hour + minute)  # @19
        if best < 0:  # @24
            return ""  # @25
        h, m = divmod(best, 60)  # @27
        return f"{h:02d}:{m:02d}"  # @28
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),4,4)
    for x in a:
        data.range(x,0,9)
    return s.largestTimeFromDigits(a)
