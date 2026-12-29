class Solution:  # @4 封装本题解法。
    def minimumDeviation(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        items = []  # @7
        for i in range(0, n):  # @8
            x = nums[i]  # @9
            if x % 2 == 1:  # @10
                x *= 2  # @11
            while x > 0:  # @13
                items.append((x, i))  # @14
                if x % 2 == 1:  # @15
                    x = 0  # @16
                else:  # @17
                    x //= 2  # @18
        items.sort()  # @22
        m = len(items)  # @23
        freq = [0] * (n)  # @24
        cover = 0  # @25
        l = 0  # @26
        best = 2100000000  # @27
        for r in range(0, m):  # @28
            id = items[r][1]  # @29
            if freq[id] == 0:  # @30
                cover += 1  # @31
            freq[id] += 1  # @33
            while cover == n:  # @34
                width = items[r][0] - items[l][0]  # @35
                best = min(best, width)  # @36
                old = items[l][1]  # @37
                freq[old] -= 1  # @38
                if freq[old] == 0:  # @39
                    cover -= 1  # @40
                l += 1  # @42
        return best  # @45
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),2,48)
    for z in a:
        data.range(z,1,1000000000)
    return s.minimumDeviation(a)
