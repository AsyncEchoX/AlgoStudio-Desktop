class Solution:  # @4 封装本题解法。
    def findRadius(self, houses: list[int], heaters: list[int]) -> int:  # @5
        n = len(houses)  # @6
        m = len(heaters)  # @7
        h = heaters.copy()  # @8
        h.sort()  # @9
        radius = 0  # @10
        a = houses.copy()  # @11
        a.sort()  # @12
        j = 0  # @13
        for i in range(0, n):  # @14
            x = a[i]  # @15
            while j + 1 < m and abs(h[j + 1] - x) <= abs(h[j] - x):  # @16
                j += 1  # @17
            distance = abs(h[j] - x)  # @19
            radius = max(radius, distance)  # @20
        return radius  # @22
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,40)
    for z in a:
        data.range(z,1,1000000000)
    b = data.ints()
    data.range(len(b),1,40)
    for z in b:
        data.range(z,1,1000000000)
    return s.findRadius(a, b)
