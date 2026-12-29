class Solution:  # @4 封装本题解法。
    def findRadius(self, houses: list[int], heaters: list[int]) -> int:  # @5
        n = len(houses)  # @6
        m = len(heaters)  # @7
        h = heaters.copy()  # @8
        h.sort()  # @9
        radius = 0  # @10
        for i in range(0, n):  # @11
            x = houses[i]  # @12
            left = 0  # @13
            right = m  # @14
            while left < right:  # @15
                mid = left + (right - left) // 2  # @16
                if h[mid] < x:  # @17
                    left = mid + 1  # @18
                else:  # @19
                    right = mid  # @20
            distance = 1000000000  # @23
            if left < m:  # @24
                distance = h[left] - x  # @25
            if left > 0:  # @27
                distance = min(distance, x - h[left - 1])  # @28
            radius = max(radius, distance)  # @30
        return radius  # @32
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
